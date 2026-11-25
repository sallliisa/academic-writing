#!/usr/bin/env python3
"""Deterministic partition, stitch, and verify CLI for the essence-rewrite skill."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FROZEN_MARKER_RE = re.compile(r"^<!--\s*frozen:\s*([a-z0-9._-]+)\s*-->$")
TABLE_CAPTION_RE = re.compile(r"^\*\*(?:Tabel|Table)\s+([0-9A-Za-z.\-]+)\b.*\*\*$")
FIGURE_CAPTION_RE = re.compile(r"^\*\*(?:Gambar|Figure|Fig\.)\s+([0-9A-Za-z.\-]+)\b.*\*\*$")
SOURCE_LINE_RE = re.compile(r"^(?:Sumber|Source)\s*:", re.IGNORECASE)
EQUATION_OP_RE = re.compile(r"[×÷≈±≤≥∑√]|/\s*[A-Za-z0-9(]|100%")


def slugify(text: str, max_len: int = 48) -> str:
    cleaned = re.sub(r"[*_`]", "", text.lower())
    cleaned = re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")
    return cleaned[:max_len].rstrip("-") or "section"


def split_blocks(body: str) -> list[str]:
    """Split markdown body into blocks separated by blank lines, preserving fenced code blocks."""
    lines = body.split("\n")
    blocks: list[str] = []
    buf: list[str] = []
    in_fence = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            buf.append(line)
            continue
        if not in_fence and stripped == "":
            if buf:
                blocks.append("\n".join(buf))
                buf = []
        else:
            buf.append(line)
    if buf:
        blocks.append("\n".join(buf))
    return blocks


def is_table_block(block: str) -> bool:
    lines = [l.strip() for l in block.split("\n") if l.strip()]
    return len(lines) >= 2 and all(l.startswith("|") for l in lines)


def is_fence_block(block: str) -> bool:
    s = block.strip()
    return s.startswith("```") and s.endswith("```")


def is_equation_block(block: str) -> bool:
    lines = [l.strip() for l in block.split("\n") if l.strip()]
    if len(lines) != 1:
        return False
    s = lines[0]
    if s.startswith("$$") and s.endswith("$$"):
        return True
    if "=" in s and not s.endswith(".") and len(s) <= 120 and EQUATION_OP_RE.search(s):
        return True
    return False


def is_figure_caption(block: str) -> bool:
    lines = [l.strip() for l in block.split("\n") if l.strip()]
    return len(lines) == 1 and bool(FIGURE_CAPTION_RE.match(lines[0]))


def is_table_caption(block: str) -> bool:
    lines = [l.strip() for l in block.split("\n") if l.strip()]
    return len(lines) == 1 and bool(TABLE_CAPTION_RE.match(lines[0]))


def is_source_line(block: str) -> bool:
    lines = [l.strip() for l in block.split("\n") if l.strip()]
    return len(lines) == 1 and bool(SOURCE_LINE_RE.match(lines[0]))


def make_unique_id(base: str, used: set[str]) -> str:
    candidate = base
    n = 2
    while candidate in used:
        candidate = f"{base}-{n}"
        n += 1
    used.add(candidate)
    return candidate


def cmd_partition(args: argparse.Namespace) -> int:
    source_path = Path(args.source).resolve()
    out_dir = Path(args.out).resolve()
    freeze_titles = {t.strip().lower() for t in args.freeze_sections.split(",") if t.strip()}

    raw = source_path.read_text(encoding="utf-8")
    had_crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    trailing_newline = text.endswith("\n")
    lines = text.split("\n")
    if trailing_newline:
        lines = lines[:-1]

    # Split into raw sections by headings
    raw_sections: list[dict] = []
    cur: dict | None = None
    preamble_lines: list[str] = []

    for line in lines:
        m = HEADING_RE.match(line)
        if m:
            if cur is not None:
                raw_sections.append(cur)
            cur = {
                "level": len(m.group(1)),
                "heading": line,
                "title": m.group(2).strip(),
                "lines": [],
            }
        else:
            if cur is None:
                preamble_lines.append(line)
            else:
                cur["lines"].append(line)
    if cur is not None:
        raw_sections.append(cur)

    if any(l.strip() for l in preamble_lines):
        raw_sections.insert(0, {
            "level": 0,
            "heading": "",
            "title": "preamble",
            "lines": preamble_lines,
        })

    frozen_dir = out_dir / "frozen"
    slices_dir = out_dir / "source_slices"
    essence_dir = out_dir / "essence"
    drafts_dir = out_dir / "drafts"
    for d in (frozen_dir, slices_dir, essence_dir, drafts_dir):
        d.mkdir(parents=True, exist_ok=True)

    used_frozen_ids: set[str] = set()
    manifest_sections: list[dict] = []

    for idx, sec in enumerate(raw_sections, 1):
        slug = f"{idx:02d}-{slugify(sec['title'])}"
        body = "\n".join(sec["lines"]).strip("\n")

        # Whole frozen section (e.g. DAFTAR PUSTAKA)
        if sec["title"].lower() in freeze_titles:
            fid = make_unique_id(f"sec-{slugify(sec['title'])}", used_frozen_ids)
            full_sec = f"{sec['heading']}\n\n{body}" if body else sec["heading"]
            (frozen_dir / f"{fid}.md").write_text(full_sec + "\n", encoding="utf-8")
            manifest_sections.append({
                "index": idx,
                "slug": slug,
                "level": sec["level"],
                "heading": sec["heading"],
                "title": sec["title"],
                "kind": "frozen_section",
                "frozen_ids": [fid],
                "prose_words": 0,
            })
            continue

        if not body.strip():
            manifest_sections.append({
                "index": idx,
                "slug": slug,
                "level": sec["level"],
                "heading": sec["heading"],
                "title": sec["title"],
                "kind": "heading_only",
                "frozen_ids": [],
                "prose_words": 0,
            })
            continue

        blocks = split_blocks(body)
        slice_blocks: list[str] = []
        sec_frozen_ids: list[str] = []
        prose_words = 0

        i = 0
        while i < len(blocks):
            blk = blocks[i]

            # Table caption + table (+ optional Sumber line)
            if is_table_caption(blk) and i + 1 < len(blocks) and is_table_block(blocks[i + 1]):
                m = TABLE_CAPTION_RE.match(blk.strip())
                label = m.group(1).lower().replace(".", "-") if m else str(idx)
                parts = [blk, blocks[i + 1]]
                step = 2
                if i + 2 < len(blocks) and is_source_line(blocks[i + 2]):
                    parts.append(blocks[i + 2])
                    step = 3
                fid = make_unique_id(f"tabel-{label}", used_frozen_ids)
                (frozen_dir / f"{fid}.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
                slice_blocks.append(f"<!-- frozen: {fid} -->")
                sec_frozen_ids.append(fid)
                i += step
                continue

            # Uncaptioned table / boxed prompt (+ optional Sumber line)
            if is_table_block(blk):
                parts = [blk]
                step = 1
                if i + 1 < len(blocks) and is_source_line(blocks[i + 1]):
                    parts.append(blocks[i + 1])
                    step = 2
                fid = make_unique_id(f"box-{slug[:20]}", used_frozen_ids)
                (frozen_dir / f"{fid}.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
                slice_blocks.append(f"<!-- frozen: {fid} -->")
                sec_frozen_ids.append(fid)
                i += step
                continue

            # Figure caption
            if is_figure_caption(blk):
                m = FIGURE_CAPTION_RE.match(blk.strip())
                label = m.group(1).lower().replace(".", "-") if m else str(idx)
                fid = make_unique_id(f"gambar-{label}", used_frozen_ids)
                (frozen_dir / f"{fid}.md").write_text(blk + "\n", encoding="utf-8")
                slice_blocks.append(f"<!-- frozen: {fid} -->")
                sec_frozen_ids.append(fid)
                i += 1
                continue

            # Fenced code block
            if is_fence_block(blk):
                fid = make_unique_id(f"code-{slug[:20]}", used_frozen_ids)
                (frozen_dir / f"{fid}.md").write_text(blk + "\n", encoding="utf-8")
                slice_blocks.append(f"<!-- frozen: {fid} -->")
                sec_frozen_ids.append(fid)
                i += 1
                continue

            # Standalone equation
            if is_equation_block(blk):
                fid = make_unique_id(f"eq-{slug[:20]}", used_frozen_ids)
                (frozen_dir / f"{fid}.md").write_text(blk + "\n", encoding="utf-8")
                slice_blocks.append(f"<!-- frozen: {fid} -->")
                sec_frozen_ids.append(fid)
                i += 1
                continue

            # Regular prose block
            slice_blocks.append(blk)
            prose_words += len(blk.split())
            i += 1

        slice_text = (f"{sec['heading']}\n\n" if sec["heading"] else "") + "\n\n".join(slice_blocks) + "\n"
        (slices_dir / f"{slug}.md").write_text(slice_text, encoding="utf-8")

        manifest_sections.append({
            "index": idx,
            "slug": slug,
            "level": sec["level"],
            "heading": sec["heading"],
            "title": sec["title"],
            "kind": "prose",
            "frozen_ids": sec_frozen_ids,
            "prose_words": prose_words,
        })

    manifest = {
        "source": str(source_path),
        "line_ending": "crlf" if had_crlf else "lf",
        "trailing_newline": trailing_newline,
        "sections": manifest_sections,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    prose_count = sum(1 for s in manifest_sections if s["kind"] == "prose")
    frozen_count = len(used_frozen_ids)
    total_words = sum(s["prose_words"] for s in manifest_sections)
    print(f"Partitioned {source_path.name}: {len(manifest_sections)} sections ({prose_count} prose, {total_words} prose words), {frozen_count} frozen blocks -> {out_dir}")
    return 0


def splice_frozen(text: str, frozen_dir: Path, expected_ids: list[str], slug: str) -> tuple[str, list[str]]:
    errors: list[str] = []
    out_lines: list[str] = []
    replaced: set[str] = set()

    for line in text.replace("\r\n", "\n").split("\n"):
        m = FROZEN_MARKER_RE.match(line.strip())
        if m:
            fid = m.group(1)
            fpath = frozen_dir / f"{fid}.md"
            if not fpath.exists():
                errors.append(f"{slug}: unknown frozen marker '{fid}'")
                out_lines.append(line)
            else:
                out_lines.append(fpath.read_text(encoding="utf-8").rstrip("\n"))
                replaced.add(fid)
        else:
            out_lines.append(line)

    assembled = "\n".join(out_lines)
    for fid in expected_ids:
        if fid not in replaced:
            fpath = frozen_dir / f"{fid}.md"
            verbatim = fpath.read_text(encoding="utf-8").strip()
            if verbatim not in assembled:
                errors.append(f"{slug}: missing frozen block '{fid}'")
    return assembled, errors


def cmd_stitch(args: argparse.Namespace) -> int:
    manifest_path = Path(args.manifest).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    workdir = manifest_path.parent
    frozen_dir = workdir / "frozen"
    draft_dir = Path(args.draft_dir).resolve()
    fallback_dir = Path(args.fallback).resolve() if args.fallback else None
    only_present = getattr(args, "only_present", False)

    parts: list[str] = []
    errors: list[str] = []

    for sec in manifest["sections"]:
        kind = sec["kind"]
        slug = sec["slug"]
        if kind == "heading_only":
            if not only_present:
                parts.append(sec["heading"])
        elif kind == "frozen_section":
            if not only_present:
                fid = sec["frozen_ids"][0]
                parts.append((frozen_dir / f"{fid}.md").read_text(encoding="utf-8").rstrip("\n"))
        elif kind == "prose":
            cand = draft_dir / f"{slug}.md"
            if not cand.exists() and fallback_dir is not None:
                cand = fallback_dir / f"{slug}.md"
            if not cand.exists():
                if only_present:
                    continue
                errors.append(f"{slug}: missing draft file in {draft_dir}")
                continue
            raw = cand.read_text(encoding="utf-8").strip("\n")
            spliced, sec_errs = splice_frozen(raw, frozen_dir, sec["frozen_ids"], slug)
            errors.extend(sec_errs)
            parts.append(spliced)

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    joined = "\n\n".join(parts)
    if manifest.get("trailing_newline", True):
        joined += "\n"
    if manifest.get("line_ending") == "crlf":
        joined = joined.replace("\n", "\r\n")

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(joined, encoding="utf-8")
    print(f"Stitched {len(parts)} sections -> {out_path}")
    return 0


def strip_non_prose(text: str, frozen_dir: Path, frozen_ids: list[str]) -> str:
    t = text.replace("\r\n", "\n")
    for fid in frozen_ids:
        fpath = frozen_dir / f"{fid}.md"
        if fpath.exists():
            t = t.replace(fpath.read_text(encoding="utf-8").strip(), "\n")
    lines = []
    for line in t.split("\n"):
        s = line.strip()
        if HEADING_RE.match(s) or FROZEN_MARKER_RE.match(s):
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def tokenize(text: str, mask_tokens: list[str] | None = None) -> list[str]:
    t = re.sub(r"[*_`]", "", text.lower())
    if mask_tokens:
        for tok in sorted(mask_tokens, key=len, reverse=True):
            clean_tok = re.sub(r"[*_`()]", "", tok.lower()).strip()
            if len(clean_tok) >= 3:
                t = t.replace(clean_tok, " ")
    return re.findall(r"[a-z0-9]+(?:[.,/-][a-z0-9]+)*", t)


def ngrams(tokens: list[str], n: int) -> set[tuple[str, ...]]:
    return {tuple(tokens[i : i + n]) for i in range(max(0, len(tokens) - n + 1))}


def jaccard(a: set, b: set) -> float:
    return 0.0 if (not a and not b) else len(a & b) / len(a | b)


def rouge_l(a: list[str], b: list[str]) -> float:
    if not a or not b:
        return 0.0
    prev = [0] * (len(b) + 1)
    for x in a:
        curr = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            curr[j] = prev[j - 1] + 1 if x == y else (prev[j] if prev[j] >= curr[j - 1] else curr[j - 1])
        prev = curr
    l = prev[-1]
    p, r = l / len(b), l / len(a)
    return 0.0 if (p + r) == 0 else (2 * p * r) / (p + r)


def parse_keep_exact(essence_path: Path) -> list[str]:
    text = essence_path.read_text(encoding="utf-8")
    tokens: list[str] = []
    for m in re.finditer(r"^Keep exact:\s*(.+)$", text, re.MULTILINE):
        tokens.extend(re.findall(r"`([^`]+)`", m.group(1)))
    return tokens


def extract_hard_numbers(prose: str) -> set[str]:
    """Extract ratios, percentages, decimals, ranges, years, and case codes (ignoring bare single digits 0-9)."""
    plain = re.sub(r"[*_`]", "", prose)
    found: set[str] = set()
    # Ratios, ranges, decimals, percentages, multi-digit numbers, case codes
    for m in re.findall(r"\bT\d+(?:-C\d+)?\b|\b\d+/\d+\b|\b\d+[.,]\d+(?:[–-]\d+[.,]\d+)?%?\b|\b\d{2,}%?\b", plain):
        found.add(m)
    return found


def check_token_present(tok: str, plain_text: str) -> bool:
    low = plain_text.lower()
    # Handle citation formats like "(Chaudhuri dkk., 2011)" vs "Chaudhuri dkk. (2011)"
    if re.search(r"\b(19|20)\d{2}[a-z]?\b", tok) and ("(" in tok or "dkk" in tok.lower() or "et al" in tok.lower() or "dan" in tok.lower() or "&" in tok):
        year = re.search(r"\b(19|20)\d{2}[a-z]?\b", tok).group(0)
        words = re.findall(r"[A-Za-zÀ-ÿ]+", tok)
        lead = next((w for w in words if w.lower() not in {"dkk", "et", "al", "dan", "and"}), "")
        return bool(lead) and (lead.lower() in low) and (year in low)
    # Normalize whitespace and optional italics around the token
    clean = re.sub(r"[*_`]", "", tok).strip().lower()
    return clean in low


def cmd_verify(args: argparse.Namespace) -> int:
    manifest_path = Path(args.manifest).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    workdir = manifest_path.parent
    frozen_dir = workdir / "frozen"
    draft_dir = Path(args.draft_dir).resolve()
    essence_dir = Path(args.essence).resolve() if args.essence else None
    source_dir = Path(args.source).resolve() if args.source else None
    scope = args.scope.lower() if args.scope else None

    checked = 0
    total_errors = 0
    rows = []

    for sec in manifest["sections"]:
        if sec["kind"] != "prose":
            continue
        slug = sec["slug"]
        if scope and scope not in slug.lower() and scope not in sec["title"].lower():
            continue
        draft_path = draft_dir / f"{slug}.md"
        if not draft_path.exists():
            continue

        checked += 1
        raw = draft_path.read_text(encoding="utf-8")
        lines = [l for l in raw.replace("\r\n", "\n").split("\n") if l.strip()]
        errors: list[str] = []
        warnings: list[str] = []

        # 1. Heading check
        if sec["heading"] and (not lines or lines[0].strip() != sec["heading"]):
            errors.append(f"heading mismatch (expected '{sec['heading']}')")

        # 2. Frozen blocks check
        for fid in sec["frozen_ids"]:
            marker_ok = bool(re.search(rf"^<!--\s*frozen:\s*{re.escape(fid)}\s*-->$", raw, re.MULTILINE))
            fpath = frozen_dir / f"{fid}.md"
            verbatim_ok = fpath.exists() and (fpath.read_text(encoding="utf-8").strip() in raw)
            if not (marker_ok or verbatim_ok):
                errors.append(f"missing frozen '{fid}'")

        prose = strip_non_prose(raw, frozen_dir, sec["frozen_ids"])
        plain = re.sub(r"[*_`]", "", raw)

        # 3. Semicolon check
        if args.no_semicolons and ";" in prose:
            errors.append("semicolon in prose")

        # 4. Keep exact check
        keep_tokens: list[str] = []
        if essence_dir:
            epath = essence_dir / f"{slug}.md"
            if epath.exists():
                keep_tokens = parse_keep_exact(epath)
                missing_toks = [t for t in keep_tokens if not check_token_present(t, plain)]
                if missing_toks:
                    errors.append(f"missing exact: {missing_toks}")

        # 5. Source number conservation & overlap diagnostic
        j3 = rl = j3_unp = None
        if source_dir:
            spath = source_dir / f"{slug}.md"
            if spath.exists():
                src_raw = spath.read_text(encoding="utf-8")
                src_prose = strip_non_prose(src_raw, frozen_dir, sec["frozen_ids"])
                src_nums = extract_hard_numbers(src_prose)
                dft_nums = extract_hard_numbers(prose)
                missing_nums = sorted(src_nums - dft_nums)
                extra_nums = sorted(dft_nums - src_nums)
                if missing_nums:
                    errors.append(f"missing numbers/codes: {missing_nums}")
                if extra_nums:
                    warnings.append(f"extra numbers/codes: {extra_nums}")
                ta, tb = tokenize(src_prose), tokenize(prose)
                j3 = jaccard(ngrams(ta, 3), ngrams(tb, 3))
                rl = rouge_l(ta, tb)
                if keep_tokens:
                    ma, mb = tokenize(src_prose, keep_tokens), tokenize(prose, keep_tokens)
                    j3_unp = jaccard(ngrams(ma, 3), ngrams(mb, 3))
                if j3 > 0.65 and len(tb) >= 25:
                    warnings.append(f"high overlap J3={j3:.3f} (check for source leakage)")

        if errors:
            total_errors += len(errors)
        rows.append((slug, len(tokenize(prose)), j3, rl, j3_unp, errors, warnings))

    if checked == 0:
        print(f"No matching draft files found in {draft_dir}", file=sys.stderr)
        return 1

    print(f"{'Subsection':<38} {'Words':>5} {'J3':>6} {'RL':>6} {'J3_unp':>6}  Status")
    for slug, words, j3, rl, j3_unp, errs, warns in rows:
        j3_s = f"{j3:.3f}" if j3 is not None else "  -  "
        rl_s = f"{rl:.3f}" if rl is not None else "  -  "
        u_s = f"{j3_unp:.3f}" if j3_unp is not None else "  -  "
        if errs:
            status = "FAIL: " + " | ".join(errs)
            if warns:
                status += " | WARN: " + " | ".join(warns)
        elif warns:
            status = "WARN: " + " | ".join(warns)
        else:
            status = "OK"
        print(f"{slug[:38]:<38} {words:>5} {j3_s:>6} {rl_s:>6} {u_s:>6}  {status}")

    print(f"\nChecked {checked} subsection(s): {total_errors} hard error(s).")
    return 1 if total_errors else 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Partition, stitch, and verify essence-based rewrites.")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_part = sub.add_parser("partition", help="Split manuscript by heading and extract frozen artifacts.")
    p_part.add_argument("source", help="Source markdown file.")
    p_part.add_argument("--out", required=True, help="Working directory to write manifest, frozen/, and source_slices/.")
    p_part.add_argument(
        "--freeze-sections",
        default="DAFTAR PUSTAKA,REFERENCES,BIBLIOGRAPHY",
        help="Comma-separated section titles to freeze verbatim.",
    )
    p_part.set_defaults(func=cmd_partition)

    p_st = sub.add_parser("stitch", help="Reassemble realized subsections and frozen artifacts into one markdown file.")
    p_st.add_argument("draft_dir", help="Directory containing realized <slug>.md files.")
    p_st.add_argument("--manifest", required=True, help="Path to manifest.json.")
    p_st.add_argument("--out", required=True, help="Output markdown path.")
    p_st.add_argument("--fallback", help="Optional fallback directory for subsections absent from draft_dir.")
    p_st.add_argument("--only-present", action="store_true", help="Assemble only subsections present in draft_dir (for single-chapter outputs).")
    p_st.set_defaults(func=cmd_stitch)

    p_ver = sub.add_parser("verify", help="Verify headings, frozen blocks, exact tokens, numbers, and overlap.")
    p_ver.add_argument("draft_dir", help="Directory containing realized <slug>.md files.")
    p_ver.add_argument("--manifest", required=True, help="Path to manifest.json.")
    p_ver.add_argument("--essence", help="Directory containing extracted essence files (for Keep exact checks).")
    p_ver.add_argument("--source", help="Directory containing source_slices/ (for number conservation and overlap).")
    p_ver.add_argument("--no-semicolons", action="store_true", help="Fail if any semicolon appears in prose.")
    p_ver.add_argument("--scope", help="Filter subsections by slug or title substring.")
    p_ver.set_defaults(func=cmd_verify)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
