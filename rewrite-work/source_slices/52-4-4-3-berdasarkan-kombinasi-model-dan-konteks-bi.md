### 4.4.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Tabel 4.8 menunjukkan hasil empat kombinasi model dan konteks bisnis pada T2-C1 dan T3-C1. Setiap kombinasi menghasilkan enam jawaban dari tiga pengulangan pada kedua kasus.

<!-- frozen: tabel-4-8 -->

Dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing memperoleh 6/6 PASS. Tanpa konteks bisnis, Muse Spark 1.3 memperoleh 5/6 PASS dan DeepSeek v4 Flash memperoleh 3/6 PASS. Seluruh jawaban T2-C1 memperoleh PASS pada keempat kombinasi.

Pada T3-C1, *expected result* berisi Gol. 5 untuk Januari dan Februari dengan volume 0 dan LHR 0. Tanpa konteks bisnis, Gol. 5 untuk kedua bulan itu tidak ada dalam jawaban Muse Spark 1.3 pada pengulangan kedua ataupun DeepSeek v4 Flash pada ketiga pengulangan. Keempat jawaban dinilai FAIL karena ringkasan golongan kendaraan tidak lengkap, meskipun nilai yang dicantumkan sudah sesuai dengan *expected result*.

Pada ketiga pengulangan DeepSeek v4 Flash tanpa konteks bisnis, agen membuat daftar golongan kendaraan berdasarkan data volume yang ada pada setiap bulan. Gol. 5 tidak ada dalam data volume untuk Januari dan Februari, sehingga tidak dicantumkan dalam ringkasan. Sebagai pembanding, pada pengulangan pertama dengan konteks bisnis, DeepSeek v4 Flash menggunakan seluruh golongan kendaraan dari data master. Jika tidak ada data volume untuk suatu golongan, agen mencantumkan volume 0 dan LHR 0, sehingga Gol. 5 tetap dicantumkan untuk kedua bulan itu.
