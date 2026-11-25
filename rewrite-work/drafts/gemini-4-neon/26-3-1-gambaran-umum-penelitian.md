## 3.1. Gambaran Umum Penelitian

Penelitian ini menerapkan pendekatan komparatif kuantitatif untuk menilai ketepatan jawaban agen pada kasus analisis operasional HKA TROM. Setiap kasus memuat pertanyaan analisis beserta format jawaban sehingga agen mengeluarkan jawaban akhir berbentuk JSON yang dapat dinilai dengan mencocokkan struktur dan nilainya terhadap expected result. Pengujian dijalankan pada kondisi dengan dan tanpa konteks bisnis. Pada kedua kondisi tersebut, Muse Spark 1.3 dan DeepSeek v4 Flash memakai kasus, data, tool, serta prompt yang sama. Expected result untuk setiap kasus juga dipertahankan sama dan tidak dapat diakses oleh agen.

Secara keseluruhan, penelitian berlangsung dalam lima tahap yang diringkas pada Gambar 3.1. Penelitian diawali dengan penyiapan data dan expected result untuk 15 kasus berdasarkan aturan HKA TROM. Berikutnya disusun prompt berisi pertanyaan dalam bahasa Indonesia beserta instruksi format jawaban JSON, serta dokumen konteks bisnis yang menjelaskan data dan aturan analisis. Saat generasi jawaban berlangsung, agen membaca data lalu menyusun jawaban mengikuti prompt yang diterima. Setiap jawaban akhir dibandingkan dengan expected result untuk menetapkan status PASS atau FAIL. Pada tahap analisis hasil, tingkat keberhasilan kedua model dibandingkan antara pengujian dengan dan tanpa konteks bisnis, disertai pemeriksaan atas jawaban yang gagal serta perbedaan hasil pada tiga pengulangan.

<!-- frozen: gambar-3-1 -->

Sebanyak 15 kasus dalam penelitian ini dikelompokkan ke dalam sembilan jenis tugas, yaitu T1 hingga T9. Sebagai contoh, kode T1-C2 menandakan kasus kedua pada jenis tugas T1. Pada masing-masing pengujian dengan dan tanpa konteks bisnis, setiap model menjalankan seluruh 15 kasus sebanyak tiga kali sehingga terkumpul 45 jawaban per model per kondisi. Dengan dua model yang diuji, tersedia 90 jawaban pada setiap kondisi pengujian dan 180 jawaban secara keseluruhan. Rincian pengujian tersebut disajikan pada Tabel 3.1.

<!-- frozen: tabel-3-1 -->
