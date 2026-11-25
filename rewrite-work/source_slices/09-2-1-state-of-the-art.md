## 2.1. State-of-the-art

Penelitian terkait *Agentic Business Intelligence* mencakup penggunaan bahasa alami untuk mengakses data, agen berbasis LLM untuk menjalankan analisis, dan evaluasi agen pada tugas bisnis. Perbandingan penelitian tersebut disajikan pada Tabel 2.1.

<!-- frozen: tabel-2-1 -->

Sawant dan Sonawane (2024) membahas antarmuka bahasa alami yang memungkinkan pengguna mengakses data tanpa menulis *query* sendiri. Sistem dengan antarmuka tersebut masih kesulitan memahami pertanyaan analitis yang kompleks, termasuk konteks dan arti data yang dimaksud pengguna. Selain memahami pertanyaan pengguna, agen perlu memilih sumber data dan menentukan langkah analisis untuk menjawabnya.

Rumiantsau dan Fokeev (2026) membandingkan model yang hanya menerima skema data dengan model yang juga menerima dokumen konteks bisnis. Pada kedua kondisi, model menghasilkan satu *query* SQL per pertanyaan tanpa menerima umpan balik eksekusi atau kesempatan memperbaiki *query*. Pada 99 pertanyaan *retail*, penambahan dokumen tersebut meningkatkan *Analytical Pass Rate* sebesar 17,2–23,2 poin persentase. Claude Sonnet 4.6 digunakan sebagai *judge* untuk menilai jawaban dengan mempertimbangkan hasil eksekusi *query*.

Kemampuan agen menjalankan tugas diuji dalam AgentBench pada berbagai lingkungan interaktif. Pengujian tersebut menemukan kendala dalam penalaran, pengambilan keputusan, dan kepatuhan terhadap instruksi (X. Liu dkk., 2024). Untuk tugas *data science*, Data Interpreter menggunakan perencanaan berbasis graf dan verifikasi bertahap selama analisis berlangsung (Hong dkk., 2025).

Tugas bisnis yang digunakan dalam evaluasi agen cukup beragam. InsightBench menilai *insight* dan ringkasan hasil analisis yang bersifat *open-ended* (Sahu dkk., 2025), sedangkan EnterpriseBench mencakup pekerjaan dari beberapa fungsi organisasi (Vishwakarma dkk., 2025). Spider 2.0 menguji *workflow Text-to-SQL* pada lingkungan *enterprise*, yang memerlukan pemahaman terhadap metadata dan dokumentasi data (Lei dkk., 2025).

DABstep menggunakan pertanyaan analisis dari kegiatan operasional Adyen, perusahaan penyedia layanan pembayaran (Adyen, n.d.). Agen perlu membaca data terstruktur dan dokumentasi bisnis, lalu menjalankan beberapa langkah analisis. Jawaban akhirnya dibandingkan dengan *expected result*, yaitu jawaban yang diharapkan untuk pertanyaan tersebut. Aturan perbandingannya disesuaikan dengan tipe jawaban (Egg dkk., 2025).

Dalam penelitian ini, kasus analisis operasional menggunakan data sintetis yang mengikuti skema HKA TROM. Setiap kasus meminta hasil perhitungan atau penentuan status, seperti rata-rata durasi transaksi dan status penyelesaian insiden. *Expected result* disiapkan berdasarkan data dan aturan bisnis HKA TROM sebelum pengujian, lalu digunakan untuk menilai jawaban akhir agen.

Nama tabel dan kolom belum tentu menjelaskan arti data dan aturan perhitungannya. Penjelasan tersebut diberikan melalui dokumen konteks bisnis. Untuk melihat apakah ketepatan jawaban berubah ketika dokumen itu tersedia, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing diuji dengan dan tanpa akses ke dokumen konteks bisnis.
