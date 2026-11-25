## 2.3. Agen Berbasis Kecerdasan Buatan

Agen berbasis LLM menggunakan model bahasa untuk merencanakan dan memilih tindakan sesuai tugas yang diberikan. Melalui *tool*, agen dapat membaca data atau menjalankan fungsi di luar model. Hasil dari tindakan tersebut digunakan untuk menentukan langkah berikutnya (Wang dkk., 2024).

Interaksi ini dapat berlangsung dalam *tool call loop*. Agen memilih *tool* dan parameter *input*, menerima hasilnya, lalu menentukan apakah masih ada informasi yang perlu diperoleh (Wang dkk., 2024). Sebagai contoh, agen membaca skema untuk mengetahui kolom yang tersedia sebelum mengambil data yang sesuai dengan pertanyaan. Jika data tersebut belum cukup, agen dapat melakukan *tool call* berikutnya. Pada Data Interpreter, rencana analisis juga dapat disesuaikan berdasarkan hasil yang diperoleh selama pengerjaan tugas (Hong dkk., 2025).

Kesalahan dapat terjadi ketika agen memilih data atau memahami hasil *tool call*, sehingga perhitungan berikutnya menggunakan informasi yang keliru. AgentBench menemukan bahwa penalaran dan kepatuhan terhadap instruksi masih menjadi kendala dalam penyelesaian tugas interaktif (X. Liu dkk., 2024).
