### 4.5.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Perbandingan keempat kombinasi model dan konteks bisnis pada Tabel 4.11 mencakup kasus T4-C1 dan T5-C1. Setiap kombinasi menghasilkan enam jawaban dari tiga kali pengulangan pada kedua kasus tersebut.

<!-- frozen: tabel-4-11 -->

Pada kondisi dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash sama-sama mencatat 6/6 PASS. Tanpa konteks bisnis, Muse Spark 1.3 mencatat 4/6 PASS, sedangkan DeepSeek v4 Flash tetap mencapai 6/6 PASS. Dua jawaban yang gagal berasal dari T5-C1 pada pengulangan pertama dan pengulangan ketiga Muse Spark 1.3 tanpa konteks bisnis. Dalam T5-C1, perhitungan penyebab kecelakaan hanya memakai data insiden dengan is_accident = true. Pada kedua jawaban gagal tersebut, nilai total_cause_assignments tercatat 7, dibandingkan 5 pada *expected result*. Rincian perbedaan tiap komponennya ditampilkan pada Tabel 4.12.

<!-- frozen: tabel-4-12 -->

Pada pengulangan pertama dan pengulangan ketiga tanpa konteks bisnis, Muse Spark 1.3 membaca data dari empat insiden yang sesuai dengan ruas dan tanggal pada *prompt*. Salah satu insiden tersebut memiliki is_accident = false, dan laporan kecelakaannya memuat Kelalaian Pengemudi serta Kondisi Jalan masing-masing satu kali. Sebaliknya, pada pengulangan ketiga dengan konteks bisnis, Muse Spark 1.3 membaca aturan bahwa hanya data insiden dengan is_accident = true yang digunakan untuk menghitung penyebab kecelakaan. Agen kemudian memakai laporan dari tiga insiden yang memenuhi syarat tersebut sehingga nilai total_cause_assignments dalam jawabannya menjadi 5 dan cocok dengan *expected result*.
