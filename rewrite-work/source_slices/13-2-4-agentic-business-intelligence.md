## 2.4. Agentic Business Intelligence

*Agentic Business Intelligence* dalam penelitian ini adalah penggunaan agen untuk menjalankan analisis data bisnis. Pengguna menyampaikan pertanyaan, kemudian agen membaca data melalui *tool*, melakukan perhitungan, dan menyusun jawaban.

Untuk menjawab suatu pertanyaan, agen dapat memerlukan informasi dari beberapa sumber. Pada DABstep, agen memilih data yang diperlukan, menghubungkan informasi dari sumber yang berbeda, dan menerapkan aturan bisnis dalam perhitungan (Egg dkk., 2025). Dalam penelitian ini, data insiden HKA TROM perlu dihubungkan dengan data tindakan penanganan yang tersimpan dalam tabel terpisah. Insiden dinyatakan selesai jika memiliki minimal satu tindakan penanganan dan seluruh tindakan tersebut sudah selesai.

Setelah memperoleh data, agen dapat menjumlahkan nilai, menghitung banyaknya data, atau mencari rata-rata. Jika pertanyaan meminta hasil per kategori atau per periode, perhitungan dilakukan untuk setiap kelompok data. TableBench mencakup perhitungan total, jumlah data, dan perbandingan hasil antarperiode (Wu dkk., 2025).

Untuk menentukan status berdasarkan suatu batas, agen perlu memeriksa operator pembanding dan syarat yang berlaku. Syarat *lebih dari* tidak mencakup nilai yang tepat pada batas, sedangkan *lebih dari atau sama dengan* mencakup nilai tersebut. NumericBench menguji perbandingan lebih besar, lebih kecil, atau sama dengan, termasuk perbandingan yang digabungkan dengan kondisi tertentu (Li dkk., 2025).
