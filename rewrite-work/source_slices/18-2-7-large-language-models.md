## 2.7. Large Language Models

*Large Language Model* (LLM) adalah model bahasa yang dilatih menggunakan kumpulan teks dengan skala besar untuk mempelajari pola bahasa dan menghasilkan *output* berdasarkan konteks (Brown dkk., 2020). Pada agen, LLM digunakan untuk memilih tindakan dan menyusun jawaban dari informasi yang tersedia (Wang dkk., 2024).

Selama pengerjaan tugas, konteks yang diterima model dapat berisi *prompt*, hasil *tool call*, dan isi dokumen yang disertakan dalam *input*. Jumlah total token *input* dan *output* dalam satu permintaan dibatasi oleh *context window* (Anthropic, n.d.).

N. F. Liu dkk. (2024) menguji model dengan informasi yang ditempatkan pada bagian berbeda dalam konteks panjang. Pada tugas pencarian informasi, hasil model dipengaruhi oleh letak informasi yang dibutuhkan. Shi dkk. (2023) juga menemukan bahwa informasi yang tidak relevan dapat mengganggu model dalam menyelesaikan soal aritmetika.

Penelitian ini menggunakan Muse Spark 1.3 dari Meta dan DeepSeek v4 Flash dari DeepSeek. Keduanya mendukung *tool call* untuk meminta data melalui fungsi yang disediakan aplikasi (Meta, 2026b dan DeepSeek, 2026c). Hasil permintaan data perlu digunakan bersama aturan bisnis untuk menghitung jawaban. Penelitian ini membandingkan ketepatan jawaban kedua model ketika dokumen konteks bisnis tersedia dan ketika tidak tersedia. Pengembang dan *context window* kedua model disajikan pada Tabel 2.2.

<!-- frozen: tabel-2-2 -->
