### 3.5.1. Perbandingan Respons dan *Expected Result*

Suatu jawaban dinilai PASS apabila berbentuk JSON yang valid serta seluruh struktur dan nilainya cocok dengan expected result. Pencocokan memeriksa semua atribut, nilai, dan urutan elemen array, sedangkan urutan properti di dalam objek JSON tidak memengaruhi penilaian. Angka dibandingkan berdasarkan nilainya tanpa toleransi tambahan. Misalnya, nilai `10` dan `10.0` dinilai sama. Tabel 3.10 menampilkan contoh penilaian PASS dan FAIL pada dua jawaban agen untuk kasus T5-C1 mengenai sebaran penyebab kecelakaan pada Ruas PEKBANG selama April 2030.

<!-- frozen: tabel-3-10 -->

Jawaban A dinilai PASS karena seluruh atribut dan nilainya sesuai dengan expected result. Sebaliknya, pada Jawaban B, atribut `assignment_count` untuk `cause_id` `50` bernilai `2`, padahal nilai yang diharapkan adalah `1`. Selain itu, Jawaban B menambahkan objek dengan `cause_id` `51` pada array `causes` dan menghasilkan nilai `total_cause_assignments` sebesar `7`, padahal pada expected result nilainya `5`. Perbedaan pada beberapa bagian tersebut menyebabkan Jawaban B dinilai FAIL.
