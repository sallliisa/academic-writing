### 3.3.2. Konteks Bisnis

Dokumen konteks bisnis disusun berdasarkan pengetahuan mengenai sistem dan aturan bisnis yang didapat selama pengembangan HKA TROM. Isinya menjelaskan data serta aturan untuk analisis transaksi, lalu lintas, insiden, inspeksi, dan evaluasi SPM/SLA. Konteks bisnis tersebut dikemas dalam bentuk skill bernama `hka-trom-business-context` yang terdiri atas berkas `SKILL.md` dan enam dokumen referensi di dalam folder `references`. Isi utama dan fungsi tiap dokumen bagi agen dirangkum pada Tabel 3.7.

<!-- frozen: tabel-3-7 -->

Untuk prompt yang mencakup lebih dari satu topik analisis, `SKILL.md` memuat instruksi berikut:

<!-- frozen: box-33-3-3-2-konteks-bis -->

Sebagai contoh, `SKILL.md` mengarahkan agen untuk membaca `transactions.md` dan `spm-sla.md` saat mengevaluasi durasi transaksi berdasarkan aturan SPM/SLA. Konteks bisnis yang digunakan dalam pengujian ini dilampirkan pada Lampiran 3.
