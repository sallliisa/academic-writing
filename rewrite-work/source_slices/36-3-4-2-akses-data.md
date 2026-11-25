### 3.4.2. Akses Data

Akses ke data HKA TROM disediakan melalui tiga *tool* pada MCP server. Agen dapat melihat sumber data yang tersedia, memeriksa skema sumber yang dipilih, dan mengambil data untuk dianalisis. Agen memilih *tool* dan parameter *input*, kemudian MCP server menjalankan permintaan dan mengembalikan hasilnya.

list_entities menampilkan tabel dan *view* yang dapat dibaca tanpa memerlukan parameter *input*. Untuk melihat skema sumber data yang dipilih, describe_entity menerima nama entitas dan mengembalikan informasi kolom, *primary key*, *foreign key*, serta filter yang tersedia.

read_records mengambil satu halaman data berdasarkan entitas, kolom, filter, urutan, limit, dan cursor. *Tool* yang sama dapat digunakan untuk membaca berbagai tabel dengan menyesuaikan parameter *input*. Agen dapat melanjutkan pembacaan melalui cursor, lalu menggabungkan data dan menghitung jawaban dari hasil yang diperoleh. Tabel 3.9 merangkum *input* dan kegunaan ketiga *tool* akses data.

<!-- frozen: tabel-3-9 -->

Rincian parameter, filter, dan pagination disajikan pada Lampiran 2.
