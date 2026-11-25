### 3.2.1. Sumber dan Cakupan Data

HKA TROM merupakan sistem informasi operasional milik HK Aston untuk pengelolaan jalan tol. Data di dalamnya mencakup aktivitas pada gerbang dan ruas tol, penanganan insiden, serta kondisi dan pemeliharaan aset. Selain laporan transaksi, lalu lintas, dan inspeksi, sistem ini juga menyimpan data pendapatan tol, laporan patroli, jadwal pemeliharaan, serta perkembangan perbaikan kerusakan.

Basis data pengujian menggunakan skema HKA TROM yang diisi dengan data sintetis sebanyak 237 baris pada 15 tabel operasional. Baris data tersebut meliputi laporan pemantauan transaksi beserta rincian durasinya, laporan lalu lintas dan jumlah kendaraan, data insiden beserta tindakan penanganan, laporan kecelakaan, serta jadwal dan hasil inspeksi. Di samping itu, data master dan konfigurasi menyimpan identitas ruas, gerbang, golongan kendaraan, aset, serta parameter SPM/SLA yang diperlukan dalam analisis. Ringkasan sumber data utama menurut bidang operasional ditampilkan pada Tabel 3.2.

<!-- frozen: tabel-3-2 -->

Ruas, tanggal, gerbang, shift, atau periode yang tertulis pada setiap prompt menentukan cakupan data yang harus dianalisis. Karena agen juga dapat membaca data di luar cakupan tersebut, agen harus memilih data yang relevan terlebih dahulu sebelum menghitung jawaban.
