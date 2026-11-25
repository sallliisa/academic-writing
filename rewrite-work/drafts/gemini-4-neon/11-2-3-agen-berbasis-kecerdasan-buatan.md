## 2.3. Agen Berbasis Kecerdasan Buatan

Agen berbasis LLM menggunakan model bahasa untuk merencanakan dan memilih tindakan yang sesuai dengan tugas yang diberikan (Wang dkk., 2024). Melalui tool, agen dapat membaca data atau memanggil fungsi di luar model, lalu memanfaatkan hasil tindakan tersebut untuk menentukan langkah berikutnya. Interaksi semacam ini dapat berjalan di dalam tool call loop, saat agen memilih tool beserta parameter input, menerima hasilnya, dan menilai apakah informasi tambahan masih dibutuhkan (Wang dkk., 2024).

Sebagai contoh, agen membaca skema terlebih dahulu untuk melihat kolom yang tersedia sebelum mengambil data yang sesuai dengan pertanyaan. Jika data yang diambil belum memadai, agen dapat menjalankan tool call berikutnya. Pada Data Interpreter, rencana analisis juga dapat disesuaikan berdasarkan hasil yang didapat selama pengerjaan tugas (Hong dkk., 2025).

Kesalahan dapat muncul ketika agen keliru memilih data atau salah memahami hasil tool call, sehingga perhitungan pada langkah selanjutnya bertumpu pada informasi yang keliru. Temuan pada AgentBench juga menunjukkan bahwa penalaran dan kepatuhan terhadap instruksi masih menjadi kendala bagi agen dalam menyelesaikan tugas interaktif (X. Liu dkk., 2024).
