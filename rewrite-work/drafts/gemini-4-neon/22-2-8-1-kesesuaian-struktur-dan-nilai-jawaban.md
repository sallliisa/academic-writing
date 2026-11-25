### 2.8.1. Kesesuaian Struktur dan Nilai Jawaban

Pemeriksaan jawaban JSON mencakup struktur maupun nilai yang dihasilkan. Struktur tersebut meliputi atribut yang diminta, tipe nilai, serta urutan elemen pada array. Pada evaluasi in-context learning, DataBench memeriksa apakah output berbentuk JSON valid dan memuat atribut yang diperlukan sebelum menilai ketepatan isinya (Osés Grijalba dkk., 2024). Sementara itu, InfiAgent-DABench menggunakan format jawaban tertentu agar hasil analisis dapat diperiksa secara otomatis, dengan satu pertanyaan dinilai berhasil hanya apabila seluruh bagian jawabannya benar (Hu dkk., 2024).

Mengikuti prinsip pemeriksaan menyeluruh tersebut, jawaban pada penelitian ini diberi status PASS apabila struktur dan seluruh nilainya sesuai dengan expected result. Jika ada bagian yang tidak sesuai, jawaban dinilai FAIL.
