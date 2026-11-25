### 3.4.2. Akses Data

Akses terhadap data HKA TROM disediakan melalui tiga tool pada MCP server. Melalui ketiga tool tersebut, agen dapat melihat daftar sumber data yang tersedia, memeriksa skema sumber data yang dipilih, lalu mengambil data untuk dianalisis. Agen menentukan sendiri tool beserta parameter input yang dikirim, sementara MCP server menjalankan permintaan dan mengembalikan hasilnya.

Tool `list_entities` menampilkan daftar tabel dan view yang dapat dibaca tanpa memerlukan parameter input. Tool `describe_entity` menerima nama entitas lalu mengembalikan informasi kolom, primary key, foreign key, serta filter yang tersedia untuk memeriksa skema sumber data pilihan agen. Tool `read_records` mengambil satu halaman data berdasarkan entitas, kolom, filter, urutan, limit, dan cursor. Dengan mengubah parameter input pada `read_records`, agen dapat membaca tabel yang berbeda melalui tool yang sama. Apabila data melebihi satu halaman, agen melanjutkan pengambilan halaman berikutnya memakai cursor, lalu menggabungkan data yang terkumpul untuk menghitung jawaban. Ringkasan input dan kegunaan ketiga tool akses data disajikan pada Tabel 3.9.

<!-- frozen: tabel-3-9 -->

Rincian parameter, filter, dan mekanisme pagination dicantumkan pada Lampiran 2.
