#!/usr/bin/env python3
"""Deterministic prose linter for Indonesian technical and academic markdown."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FROZEN_MARKER_RE = re.compile(r"^<!--\s*frozen:\s*[a-z0-9._-]+\s*-->$")
CAPTION_RE = re.compile(r"^\*\*(?:Tabel|Table|Gambar|Figure|Fig\.)\s+[0-9A-Za-z.\-]+\b.*\*\*$")
SOURCE_LINE_RE = re.compile(r"^(?:Sumber|Source)\s*:", re.IGNORECASE)
LIST_ITEM_RE = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+\S")
EQUATION_OP_RE = re.compile(r"[×÷≈±≤≥∑√]|/\s*[A-Za-z0-9(]|100%")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
URL_RE = re.compile(r"https?://\S+")

SKIP_SECTIONS = {"daftar pustaka", "references", "bibliography", "glosarium", "glossary"}

UNIVERSAL_ERRORS = [
    ("calque-sedikitnya", r"\bsedikitnya\b", "Stiff purism: use 'minimal'."),
    ("calque-ambang", r"\bambang(?:\s+batas)?\b", "Stiff purism: use 'batas'."),
    ("calque-periode-lampau", r"\bperiode lampau\b", "Stiff purism: use 'periode sebelumnya'."),
    ("calque-data-induk", r"\bdata induk\b", "Calque: use 'data master'."),
    ("calque-data-sumber", r"\bdata sumber\b", "Calque: use 'sumber data'."),
    ("calque-membaca-catatan", r"\bmembaca catatan\b", "Calque of 'read records': use 'membaca data'."),
    ("calque-sistem-agen", r"\bsistem agen\b", "Calque of 'agent system': use 'agen'."),
    ("calque-menggunakan-alat", r"\bmenggunakan alat\b", "Calque: use 'tool call' or 'menggunakan tool'."),
    ("calque-antarpengulangan", r"\bantarpengulangan\b", "Awkward compound: rephrase as 'pada tiga pengulangan' or 'antara pengulangan'."),
    ("jargon-rerata-makro", r"\brerata makro\b", "Overly technical: explain the average across task types plainly."),
    ("jargon-faktorial-penuh", r"\brancangan faktorial penuh\b", "Overly technical: state the combinations tested directly."),
    ("jargon-poin-persentase", r"\bpoin\s+persentase\b", "Overly fussy: use the simpler term 'persen'."),
    (
        "abstract-stage-agent",
        r"\bTahap\s+(?:pertama|kedua|ketiga|keempat|kelima|terakhir)\s+"
        r"(?:menyiapkan|menyusun|membandingkan|menganalisis|menghasilkan|mengevaluasi|menentukan|mengumpulkan)\b",
        "Abstract stage as active subject: use passive voice or name the actor.",
    ),
]

UNIVERSAL_WARNINGS = [
    ("warn-acuan", r"\b(?:jawaban\s+)?acuan\b", "Check whether 'acuan' is a calque; use 'expected result' or 'referensi'."),
    ("warn-menafsirkan", r"\bmenafsirkan\b", "Check whether 'menafsirkan' is a calque of 'interpret'; consider 'memahami'."),
    ("warn-pelaksanaan", r"\bpelaksanaan\b", "Check whether 'pelaksanaan' is a calque of 'runs'; consider 'pengujian' or 'pengulangan'."),
    ("warn-penyebut", r"\bpenyebut\b", "Check whether 'penyebut' is a calque of 'denominator'; express the division directly."),
    ("warn-komputasi", r"\bkomputasi\b", "Check whether 'komputasi' is overly formal in context."),
    ("warn-ketentuan-jawaban", r"\bketentuan jawaban\b", "Check whether 'format jawaban' or 'expected result' is more precise."),
    ("warn-syarat-status", r"\bsyarat status\b", "Check whether 'syarat status' is a compressed calque; state the status rule explicitly."),
    ("warn-aturan-bersama", r"\baturan bersama\b", "Check whether 'aturan bersama' is a calque; consider 'instruksi umum'."),
    ("warn-hubungan-data", r"\bhubungan data\b", "Check whether 'relasi tabel' is clearer than 'hubungan data'."),
    ("warn-permintaan-analisis", r"\bpermintaan analisis\b", "Check whether 'pertanyaan' or 'prompt' reads more naturally."),
    ("warn-not-x-but-y", r"\bbukan\s+[^.,;\n]{1,60}\bmelainkan\b|\bbukan\s+pada\b", "Possible 'not X, but Y' AI contrast pattern; verify the contrast earns its place."),
    ("warn-dimensi", r"\bdimensi\s+(?:penilaian|evaluasi|analisis)\b", "Pretentious wrapper noun; use a direct verb like 'menilai secara terpisah'."),
    ("warn-sumber-kegagalan", r"\bsumber\s+kegagalan\b", "AI-sounding phrase; use plain Indonesian like 'letak kesalahannya' or 'bagian yang salah'."),
    ("warn-pertanyaan-ini-gloss", r"\bPertanyaan\s+ini\s+(?:melihat|menelaah|memeriksa|mengkaji|mengevaluasi)\b", "Possible trailing meta-explanation on a research question; let the question stand on its own."),
    ("warn-noun-stack-calque", r"\b(?:agen\s+data|batas\s+aturan\s+bisnis)\b", "Possible English noun-stack calque; unpack with a preposition or concrete noun (e.g. 'agen', 'batas indikator')."),
    ("warn-citation-ampersand", r"\([A-Z][^()\n]{1,50}\s&\s[^()\n]{1,50},\s*\d{4}[a-z]?\)", "Use Indonesian 'dan' instead of '&' in in-text citations (reserve '&' for Daftar Pustaka)."),
]


@dataclass
class Finding:
    path: Path
    line: int
    severity: str  # "ERROR" or "WARN"
    rule_id: str
    match: str
    message: str


def is_equation_line(line: str) -> bool:
    s = line.strip()
    if s.startswith("$$") and s.endswith("$$"):
        return True
    return "=" in s and not s.endswith(".") and len(s) <= 120 and bool(EQUATION_OP_RE.search(s))


def mask_non_prose_inline(line: str) -> str:
    """Replace inline code spans and URLs with spaces so regex rules ignore them."""
    masked = INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line)
    masked = URL_RE.sub(lambda m: " " * len(m.group(0)), masked)
    return masked


def extract_prose_lines(text: str) -> list[tuple[int, str]]:
    """Return (1-based line_no, raw_line) pairs for prose lines only."""
    prose_lines: list[tuple[int, str]] = []
    in_fence = False
    in_skip_section = False
    skip_level = 0

    for lineno, line in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        hm = HEADING_RE.match(s)
        if hm:
            level = len(hm.group(1))
            title = re.sub(r"[*_`]", "", hm.group(2)).strip().lower()
            if title in SKIP_SECTIONS:
                in_skip_section = True
                skip_level = level
            elif in_skip_section and level <= skip_level:
                in_skip_section = False
            continue

        if in_skip_section:
            continue
        if not s:
            continue
        if s.startswith("|") or FROZEN_MARKER_RE.match(s) or CAPTION_RE.match(s) or SOURCE_LINE_RE.match(s):
            continue
        if is_equation_line(s):
            continue

        prose_lines.append((lineno, line))

    return prose_lines


def find_single_item_lists(text: str) -> list[tuple[int, str]]:
    """Detect contiguous markdown list blocks containing exactly one item."""
    lines = text.replace("\r\n", "\n").split("\n")
    in_fence = False
    in_skip_section = False
    skip_level = 0
    hits: list[tuple[int, str]] = []

    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        hm = HEADING_RE.match(s)
        if hm:
            level = len(hm.group(1))
            title = re.sub(r"[*_`]", "", hm.group(2)).strip().lower()
            if title in SKIP_SECTIONS:
                in_skip_section = True
                skip_level = level
            elif in_skip_section and level <= skip_level:
                in_skip_section = False
            i += 1
            continue
        if in_skip_section:
            i += 1
            continue

        if LIST_ITEM_RE.match(lines[i]):
            start_line = i + 1
            first_text = s[:60]
            item_count = 0
            j = i
            while j < len(lines):
                lj = lines[j]
                sj = lj.strip()
                if LIST_ITEM_RE.match(lj):
                    item_count += 1
                    j += 1
                elif sj == "":
                    # Look ahead one line to see if list continues across a blank line
                    if j + 1 < len(lines) and LIST_ITEM_RE.match(lines[j + 1]):
                        j += 1
                    else:
                        break
                elif lj.startswith("  ") or lj.startswith("\t"):
                    # Indented continuation line of current list item
                    j += 1
                else:
                    break
            if item_count == 1:
                hits.append((start_line, first_text))
            i = j
        else:
            i += 1

    return hits


def load_rules(rules_path: Path | None, cli_no_semicolons: bool) -> dict:
    cfg = {
        "no_semicolons": cli_no_semicolons,
        "memperoleh_max_per_file": 6,
        "memperoleh_max_per_1000_words": 4.0,
        "errors": [],
        "warnings": [],
    }
    if rules_path:
        data = json.loads(rules_path.read_text(encoding="utf-8"))
        if data.get("no_semicolons"):
            cfg["no_semicolons"] = True
        if "memperoleh_max_per_file" in data:
            cfg["memperoleh_max_per_file"] = data["memperoleh_max_per_file"]
        if "memperoleh_max_per_1000_words" in data:
            cfg["memperoleh_max_per_1000_words"] = data["memperoleh_max_per_1000_words"]
        cfg["errors"] = [(r["id"], r["pattern"], r["message"]) for r in data.get("errors", [])]
        cfg["warnings"] = [(r["id"], r["pattern"], r["message"]) for r in data.get("warnings", [])]
    return cfg


def lint_file(path: Path, cfg: dict) -> list[Finding]:
    text = path.read_text(encoding="utf-8")
    prose_lines = extract_prose_lines(text)
    findings: list[Finding] = []

    error_rules = [(rid, re.compile(pat, re.IGNORECASE), msg) for rid, pat, msg in UNIVERSAL_ERRORS + cfg["errors"]]
    warn_rules = [(rid, re.compile(pat, re.IGNORECASE), msg) for rid, pat, msg in UNIVERSAL_WARNINGS + cfg["warnings"]]

    total_words = 0
    memperoleh_lines: list[int] = []

    for lineno, raw_line in prose_lines:
        clean = mask_non_prose_inline(raw_line)
        plain = re.sub(r"[*_]", "", clean)
        total_words += len(re.findall(r"[A-Za-zÀ-ÿ0-9]+", plain))

        if cfg["no_semicolons"] and ";" in plain:
            findings.append(
                Finding(path, lineno, "ERROR", "no-semicolon", ";", "Semicolon in prose; split or connect with a comma.")
            )

        for rid, rx, msg in error_rules:
            for m in rx.finditer(plain):
                findings.append(Finding(path, lineno, "ERROR", rid, m.group(0), msg))

        for rid, rx, msg in warn_rules:
            for m in rx.finditer(plain):
                findings.append(Finding(path, lineno, "WARN", rid, m.group(0), msg))

        for _ in re.finditer(r"\bmemperoleh\b", plain, re.IGNORECASE):
            memperoleh_lines.append(lineno)

    for lineno, snippet in find_single_item_lists(text):
        findings.append(
            Finding(
                path,
                lineno,
                "ERROR",
                "single-item-list",
                snippet,
                "Single-item list detected; write as a normal paragraph.",
            )
        )

    per_1k = (len(memperoleh_lines) / total_words * 1000.0) if total_words else 0.0
    if len(memperoleh_lines) >= 3 and (
        len(memperoleh_lines) > cfg["memperoleh_max_per_file"] or per_1k > cfg["memperoleh_max_per_1000_words"]
    ):
        sample = ", ".join(str(n) for n in memperoleh_lines[:8])
        if len(memperoleh_lines) > 8:
            sample += ", ..."
        findings.append(
            Finding(
                path,
                memperoleh_lines[0],
                "WARN",
                "warn-memperoleh-density",
                f"memperoleh x{len(memperoleh_lines)} ({per_1k:.1f}/1k words)",
                f"High density of 'memperoleh' (lines {sample}); replace stiff uses with 'memiliki', 'mendapat', or a direct verb.",
            )
        )

    findings.sort(key=lambda f: (f.line, 0 if f.severity == "ERROR" else 1, f.rule_id))
    return findings


def collect_targets(paths: list[str], scope: str | None) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = Path(raw).resolve()
        if p.is_dir():
            for child in sorted(p.glob("*.md")):
                if scope and scope.lower() not in child.name.lower():
                    continue
                files.append(child)
        elif p.is_file():
            files.append(p)
        else:
            print(f"ERROR: path not found: {raw}", file=sys.stderr)
            sys.exit(2)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint Indonesian technical markdown prose.")
    parser.add_argument("paths", nargs="+", help="Markdown file(s) or directory of subsection .md files.")
    parser.add_argument("--rules", type=Path, help="Optional JSON file with project-specific rules.")
    parser.add_argument("--no-semicolons", action="store_true", help="Treat semicolons in prose as errors.")
    parser.add_argument("--scope", help="When linting a directory, filter filenames by substring.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors.")
    args = parser.parse_args()

    cfg = load_rules(args.rules.resolve() if args.rules else None, args.no_semicolons)
    files = collect_targets(args.paths, args.scope)
    if not files:
        print("No markdown files matched.", file=sys.stderr)
        return 1

    total_errors = 0
    total_warnings = 0

    for fpath in files:
        findings = lint_file(fpath, cfg)
        errs = [f for f in findings if f.severity == "ERROR"]
        warns = [f for f in findings if f.severity == "WARN"]
        total_errors += len(errs)
        total_warnings += len(warns)

        if findings:
            print(f"\n=== {fpath.name} ({len(errs)} error(s), {len(warns)} warning(s)) ===")
            for f in findings:
                print(f"  L{f.line:<4d} {f.severity:<5s} [{f.rule_id}] {f.match!r} -> {f.message}")
        else:
            print(f"{fpath.name}: OK")

    print(f"\nChecked {len(files)} file(s): {total_errors} error(s), {total_warnings} warning(s).")
    if total_errors > 0 or (args.strict and total_warnings > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
