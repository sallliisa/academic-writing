### 3.2.1. Sumber dan Cakupan Data

HKA TROM merupakan sistem informasi operasional HK Aston untuk pengelolaan jalan tol. Data di dalamnya mencakup kegiatan di gerbang dan ruas tol, penanganan insiden, serta kondisi dan pemeliharaan aset. Selain laporan transaksi, lalu lintas, dan inspeksi, tersedia data pendapatan tol, laporan patroli, jadwal pemeliharaan, serta perkembangan perbaikan kerusakan.

Basis data penelitian menggunakan skema HKA TROM dan diisi dengan data sintetis. Kumpulan data uji berisi 237 baris pada 15 tabel operasional. Baris tersebut mencakup laporan pemantauan transaksi beserta rincian durasi, laporan lalu lintas dan jumlah kendaraan, data insiden berikut tindakan penanganan, laporan kecelakaan, serta jadwal dan hasil inspeksi. Data master dan konfigurasi berisi identitas ruas, gerbang, golongan kendaraan, aset, serta parameter SPM/SLA yang diperlukan dalam analisis. Tabel 3.2 merangkum sumber data utama menurut bidang operasional.

<!-- frozen: tabel-3-2 -->

Ruas, tanggal, gerbang, *shift*, atau periode dalam setiap prompt menentukan data yang harus dianalisis. Agen juga dapat membaca data di luar cakupan tersebut, sehingga perlu memilih data yang sesuai sebelum melakukan perhitungan.
