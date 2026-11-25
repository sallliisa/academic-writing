### 4.4.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Tabel 4.8 memuat hasil keempat kombinasi model dan konteks bisnis pada T2-C1 dan T3-C1. Dari tiga kali pengulangan atas kedua kasus tersebut, setiap kombinasi menghasilkan enam jawaban.

<!-- frozen: tabel-4-8 -->

Pada kondisi dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing mencapai 6/6 PASS. Sebaliknya, tanpa konteks bisnis, Muse Spark 1.3 mencatat 5/6 PASS sedangkan DeepSeek v4 Flash mencapai 3/6 PASS. Seluruh jawaban T2-C1 berstatus PASS di keempat kombinasi. Pada T3-C1, *expected result* mencantumkan Gol. 5 untuk Januari dan Februari dengan volume 0 serta LHR 0. Tanpa konteks bisnis, Gol. 5 untuk kedua bulan tersebut hilang dari jawaban Muse Spark 1.3 pada pengulangan kedua dan dari ketiga pengulangan DeepSeek v4 Flash. Keempat jawaban itu dinilai FAIL karena rekap golongan kendaraan tidak lengkap, meskipun nilai pada golongan yang tercantum sudah sesuai dengan *expected result*.

Pada ketiga pengulangan DeepSeek v4 Flash tanpa konteks bisnis, agen menyusun daftar golongan kendaraan dari data volume yang ada di tiap bulan. Karena Gol. 5 tidak terdapat dalam data volume Januari dan Februari, golongan tersebut tidak masuk ke dalam rekap. Sebagai perbandingan, pada pengulangan pertama dengan konteks bisnis, DeepSeek v4 Flash menggunakan seluruh golongan kendaraan dari data master. Ketika suatu golongan tidak memiliki data volume, agen tetap mencantumkan volume 0 dan LHR 0 sehingga Gol. 5 tetap tercatat untuk kedua bulan tersebut.
