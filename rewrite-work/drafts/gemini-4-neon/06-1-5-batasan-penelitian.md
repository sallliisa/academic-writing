## 1.5. Batasan Penelitian

Ruang lingkup penelitian ini dibatasi oleh ketentuan berikut.

1. Pengujian dibatasi pada 15 kasus dari sembilan jenis tugas analisis operasional HKA TROM yang mencakup transaksi, lalu lintas, insiden, inspeksi, dan SPM/SLA.
2. Perhitungan *expected result* dan pengujian kasus menggunakan 237 baris data sintetis yang dibuat berdasarkan struktur, relasi tabel, konfigurasi, dan aturan bisnis HKA TROM.
3. Pada kedua kondisi pengujian, agen dapat membaca sumber data, data master, dan konfigurasi melalui layanan yang sama. Agen tidak diberi kode fitur analitik, query yang dipakai fitur tersebut, hasil dashboard, *expected result*, maupun data yang telah diolah menjadi jawaban untuk kasus uji.
4. Tujuh dokumen konteks bisnis hanya tersedia pada kondisi dengan konteks bisnis dan diberikan secara bersamaan kepada agen, sehingga pengaruh tiap dokumen atau aturan tidak diuji secara terpisah.
5. Evaluasi membandingkan 180 jawaban terstruktur dari kedua model terhadap *expected result*. Hasil penilaian tersebut digunakan untuk membandingkan tingkat keberhasilan kedua model sekaligus melihat apakah hasil tiap kasus berubah pada pengulangan yang berbeda.
