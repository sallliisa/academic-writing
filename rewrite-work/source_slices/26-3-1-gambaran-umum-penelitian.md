## 3.1. Gambaran Umum Penelitian

Penelitian ini menggunakan pendekatan kuantitatif komparatif untuk mengevaluasi ketepatan jawaban agen pada kasus analisis operasional HKA TROM. Setiap kasus memuat pertanyaan analisis dan format jawaban. Jawaban akhir agen disampaikan dalam format JSON dan dinilai berdasarkan kesesuaian struktur dan nilai dengan *expected result*.

Pengujian dilakukan pada dua kondisi, yaitu dengan dan tanpa akses ke dokumen konteks bisnis. Pada kedua kondisi, Muse Spark 1.3 dan DeepSeek v4 Flash menggunakan kasus, data, *tool*, dan *prompt* yang sama. *Expected result* untuk setiap kasus juga tetap sama dan tidak dapat diakses oleh agen.

Penelitian dimulai dengan menyiapkan data dan *expected result* untuk 15 kasus berdasarkan aturan HKA TROM. Setelah itu, prompt dan dokumen konteks bisnis dibuat. Prompt berisi pertanyaan dalam bahasa Indonesia dan instruksi format jawaban JSON, sedangkan dokumen konteks bisnis menjelaskan data dan aturan analisis.

Pada tahap generasi jawaban, agen membaca data dan menghasilkan jawaban berdasarkan prompt. Jawaban tersebut kemudian dibandingkan dengan *expected result* untuk menentukan PASS atau FAIL. Pada tahap analisis hasil, tingkat keberhasilan kedua model dibandingkan pada pengujian dengan dan tanpa konteks bisnis. Jawaban yang gagal serta perbedaan hasil pada tiga pengulangan juga diperiksa. Gambar 3.1 merangkum kelima tahap penelitian.

<!-- frozen: gambar-3-1 -->

Kelima belas kasus dalam penelitian ini dikelompokkan ke dalam sembilan jenis tugas, T1 hingga T9. Kode T1-C2, misalnya, menunjukkan kasus kedua pada jenis tugas T1.

Pada setiap kondisi konteks bisnis, kedua model masing-masing menjalankan 15 kasus sebanyak tiga kali. Setiap model menghasilkan 45 jawaban pada kondisi tersebut, sehingga terdapat 90 jawaban per kondisi dan 180 jawaban secara keseluruhan. Rincian pengujian dapat dilihat pada Tabel 3.1.

<!-- frozen: tabel-3-1 -->
