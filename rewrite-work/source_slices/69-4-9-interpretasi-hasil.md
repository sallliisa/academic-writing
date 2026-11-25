## 4.9. Interpretasi Hasil

Sebanyak 170 dari 180 jawaban agen sesuai dengan *expected result* dan memperoleh PASS. Pengujian dengan konteks bisnis menghasilkan 90/90 PASS, sedangkan pengujian tanpa konteks bisnis menghasilkan 80/90 PASS dan sepuluh FAIL. Masing-masing kondisi mencakup 45 jawaban dari setiap model.

Dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing memperoleh 45/45 PASS atau 100,00%. Tanpa konteks bisnis, Muse Spark 1.3 memperoleh 41/45 PASS atau 91,11%, sedangkan DeepSeek v4 Flash memperoleh 39/45 PASS atau 86,67%. Pada kasus yang diuji, kedua model memperoleh lebih banyak PASS ketika diberi konteks bisnis.

Tanpa konteks bisnis, Muse Spark 1.3 memperoleh lebih banyak PASS dibandingkan DeepSeek v4 Flash pada volume lalu lintas dan LHR serta SPM/SLA per laporan. DeepSeek v4 Flash memperoleh lebih banyak PASS pada insiden dan penyebab kecelakaan. Pada durasi transaksi, inspeksi aset, serta SPM/SLA periode dan antarperiode, seluruh jawaban memperoleh PASS pada keempat kombinasi.

Kelengkapan jawaban ikut menentukan hasil evaluasi. Nilai yang dicantumkan dalam jawaban T3-C1 yang gagal dan satu jawaban T7-C2 sesuai dengan *expected result*. Jawaban tersebut dinilai FAIL karena rincian golongan kendaraan pada T3-C1 dan evaluasi indikator pada T7-C2 tidak lengkap.

Pada contoh T5-C1, agen memasukkan insiden dengan is_accident = false ke dalam perhitungan penyebab kecelakaan, padahal insiden tersebut seharusnya dikecualikan. Akibatnya, nilai total_cause_assignments pada jawaban menjadi 7, sedangkan nilai pada *expected result* adalah 5. Pada contoh T7-C1, agen membandingkan rata-rata durasi yang sudah dibulatkan dengan batas indikator, sehingga gardu dengan rata-rata durasi di atas batas dinyatakan memenuhi SPM/SLA.

Dengan konteks bisnis, kedua model memperoleh 15/15 PASS pada setiap pengulangan. Tanpa konteks bisnis, Muse Spark 1.3 memperoleh 14/15, 13/15, dan 14/15 PASS, sedangkan DeepSeek v4 Flash memperoleh 13/15 PASS pada masing-masing pengulangan.

Pada DeepSeek v4 Flash tanpa konteks bisnis, jumlah PASS tetap 13/15 pada setiap pengulangan. T3-C1 memperoleh FAIL pada ketiga pengulangan, sedangkan satu kasus lain yang gagal berganti menurut pengulangannya. T7-C2 memperoleh FAIL pada pengulangan pertama dan ketiga, sedangkan T7-C1 memperoleh FAIL pada pengulangan kedua. Rekap hasil per kasus dan pengulangan disajikan pada Tabel L1.2 dan Tabel L1.3 dalam Lampiran 1.

Tanpa konteks bisnis, Muse Spark 1.3 selalu memperoleh PASS pada 12 kasus, memiliki status yang berubah antara PASS dan FAIL pada tiga kasus, dan tidak memiliki kasus yang selalu FAIL. Pada DeepSeek v4 Flash, 12 kasus selalu PASS, dua kasus memiliki status yang berubah, dan satu kasus selalu FAIL. Dengan konteks bisnis, seluruh 15 kasus selalu PASS pada kedua model.

Hasil pengujian ini terbatas pada 15 kasus dengan tiga pengulangan pada setiap kombinasi. Tujuh dokumen konteks bisnis diuji bersama, sehingga perbedaan hasil belum dapat dikaitkan dengan satu dokumen tertentu. Penilaian PASS menunjukkan bahwa jawaban sesuai dengan *expected result*. Apakah jawaban tersebut membantu pengguna mengambil keputusan operasional belum dievaluasi.
