### 3.4.3. Prosedur Generasi Jawaban

Pada τ-bench, pengulangan tugas digunakan untuk memeriksa konsistensi keberhasilan agen. Setiap tugas dijalankan minimal tiga kali pada evaluasi utamanya (Yao dkk., 2025).

Setiap kasus dalam penelitian ini dijalankan tiga kali pada masing-masing model, baik dengan maupun tanpa konteks bisnis. Pada setiap pengulangan, agen menerima *prompt* dalam percakapan baru, kemudian membaca data melalui *tool* dan menghitung jawaban sesuai permintaan. Ketiga jawaban akhir dibandingkan dengan *expected result* yang sama untuk kasus tersebut.
