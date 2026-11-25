## 2.7. Large Language Models

Large Language Model (LLM) adalah model bahasa yang dilatih pada kumpulan teks berskala besar untuk mempelajari pola bahasa dan menghasilkan output yang bergantung pada konteks (Brown dkk., 2020). Di dalam agen, LLM digunakan untuk memilih tindakan serta menyusun jawaban dari informasi yang tersedia (Wang dkk., 2024).

Selama pengerjaan tugas, konteks yang diterima model dapat mencakup prompt, hasil tool call, dan isi dokumen yang disertakan pada input, dengan jumlah gabungan token input dan output dalam satu permintaan dibatasi oleh context window (Anthropic, n.d.). Selain batas kapasitas tersebut, pengujian penempatan informasi pada berbagai posisi dalam konteks panjang menunjukkan bahwa kinerja model pada tugas pencarian informasi bergantung pada letak informasi yang dibutuhkan (N. F. Liu dkk., 2024). Selain posisi, informasi yang tidak relevan juga dapat mengganggu model saat menyelesaikan soal aritmetika (Shi dkk., 2023).

Penelitian ini menggunakan Muse Spark 1.3 dari Meta dan DeepSeek v4 Flash dari DeepSeek. Kedua model mendukung tool call untuk meminta data melalui fungsi yang disediakan aplikasi, sebagaimana didokumentasikan untuk Muse Spark 1.3 (Meta, 2026b) maupun DeepSeek v4 Flash (DeepSeek, 2026c). Karena data yang dikembalikan harus dipadukan dengan aturan bisnis untuk menghitung jawaban, penelitian ini membandingkan ketepatan jawaban kedua model saat dokumen konteks bisnis tersedia dan tidak tersedia. Pengembang serta context window kedua model disajikan pada Tabel 2.2.

<!-- frozen: tabel-2-2 -->
