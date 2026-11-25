## 2.4. Agentic Business Intelligence

Pada penelitian ini, Agentic Business Intelligence berarti penggunaan agen untuk menjalankan analisis data bisnis. Saat pengguna mengajukan pertanyaan, agen membaca data melalui tool, melakukan perhitungan, dan menyusun jawabannya.

Menjawab satu pertanyaan dapat memerlukan informasi dari beberapa sumber. Pada DABstep, agen memilih data yang dibutuhkan, menautkan informasi dari sumber berbeda, dan menerapkan aturan bisnis dalam perhitungan (Egg dkk., 2025). Pola serupa muncul pada penelitian ini, ketika data insiden HKA TROM harus digabungkan dengan data tindakan penanganan yang tersimpan di tabel terpisah. Suatu insiden dinyatakan selesai jika memiliki minimal satu tindakan penanganan dan seluruh tindakan penanganan tersebut sudah selesai.

Setelah data terkumpul, agen dapat menjumlahkan nilai, menghitung jumlah data, atau menghitung rata-rata. Apabila pertanyaan meminta hasil per kategori atau per periode, perhitungan dijalankan pada masing-masing kelompok data. Operasi semacam ini dicakup dalam TableBench yang memuat perhitungan total, pencacahan, dan perbandingan hasil antarperiode (Wu dkk., 2025).

Untuk menentukan status terhadap suatu batas, agen harus mencermati operator perbandingan dan syarat yang berlaku. Operator lebih dari tidak menyertakan nilai yang tepat berada pada batas, sedangkan lebih dari atau sama dengan tetap memasukkan nilai batas tersebut. Ketepatan perbandingan lebih besar, lebih kecil, dan sama dengan, termasuk ketika digabungkan dengan syarat tertentu, diuji pada NumericBench (Li dkk., 2025).
