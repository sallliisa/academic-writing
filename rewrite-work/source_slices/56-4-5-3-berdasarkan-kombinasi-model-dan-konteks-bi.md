### 4.5.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Perbandingan empat kombinasi model dan konteks bisnis pada Tabel 4.11 mencakup T4-C1 dan T5-C1. Setiap kombinasi menghasilkan enam jawaban dari tiga pengulangan pada kedua kasus.

<!-- frozen: tabel-4-11 -->

Dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing memperoleh 6/6 PASS. Tanpa konteks bisnis, Muse Spark 1.3 memperoleh 4/6 PASS dan DeepSeek v4 Flash memperoleh 6/6 PASS. Dua jawaban yang gagal berasal dari T5-C1 pada pengulangan pertama dan ketiga Muse Spark 1.3 tanpa konteks bisnis.

Pada T5-C1, perhitungan penyebab kecelakaan hanya menggunakan data insiden dengan is_accident = true. Nilai total_cause_assignments pada kedua jawaban yang gagal adalah 7, sedangkan nilainya pada *expected result* adalah 5. Tabel 4.12 menunjukkan rincian perbedaannya.

<!-- frozen: tabel-4-12 -->

Pada pengulangan pertama dan ketiga tanpa konteks bisnis, Muse Spark 1.3 membaca data dari empat insiden yang sesuai dengan ruas dan tanggal dalam *prompt*. Salah satu insiden memiliki is_accident = false. Laporan kecelakaannya berisi Kelalaian Pengemudi dan Kondisi Jalan masing-masing satu kali.

Pada pengulangan ketiga dengan konteks bisnis, Muse Spark 1.3 membaca aturan bahwa hanya data insiden dengan is_accident = true yang digunakan untuk menghitung penyebab kecelakaan. Agen menggunakan laporan dari tiga insiden yang memenuhi syarat ini. Nilai total_cause_assignments pada jawabannya adalah 5, sesuai dengan *expected result*.
