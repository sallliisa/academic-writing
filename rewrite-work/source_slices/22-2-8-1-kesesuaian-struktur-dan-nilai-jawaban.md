### 2.8.1. Kesesuaian Struktur dan Nilai Jawaban

Pada jawaban berbentuk JSON, pemeriksaan mencakup struktur dan nilai yang dihasilkan. Struktur meliputi atribut yang diminta, tipe nilai, dan urutan elemen *array*. Dalam evaluasi *in-context learning*, DataBench memeriksa apakah *output* merupakan JSON yang valid dan memuat atribut yang diperlukan sebelum menilai ketepatan isinya (Osés Grijalba dkk., 2024).

InfiAgent-DABench menggunakan format jawaban tertentu agar hasil analisis dapat diperiksa secara otomatis. Satu pertanyaan dinilai berhasil hanya jika seluruh bagian jawabannya benar (Hu dkk., 2024). Dalam penelitian ini, jawaban diberi status PASS jika struktur dan seluruh nilainya sesuai dengan *expected result*. Jika ada bagian yang tidak sesuai, jawaban dinilai FAIL.
