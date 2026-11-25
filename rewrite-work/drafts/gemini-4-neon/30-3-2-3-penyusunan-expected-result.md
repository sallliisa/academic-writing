### 3.2.3. Penyusunan Expected Result

Expected result untuk setiap kasus dihitung dari data yang sesuai dengan prompt menggunakan aturan bisnis HKA TROM lalu dituliskan dalam format JSON. Expected result yang sama dipakai pada seluruh pengulangan dan tidak dapat diakses oleh agen. Pemilihan laporan didasarkan pada tanggal operasional yang berada dalam rentang tanggal kasus, termasuk tanggal awal dan tanggal akhir. Khusus evaluasi SPM/SLA per laporan, laporan yang dipilih juga harus sesuai dengan ruas, gerbang, dan jadwal shift yang diminta pada prompt. Setelah laporan terpilih, data durasi dikelompokkan berdasarkan nomor gardu di dalam setiap laporan untuk menghitung rata-rata durasi per gardu. Ringkasan aturan bisnis yang menjadi dasar perhitungan expected result disajikan pada Tabel 3.4.

<!-- frozen: tabel-3-4 -->

Sebagai contoh, kasus T1-C2 meminta rata-rata durasi transaksi pada Ruas BINSTA selama 25–30 Januari 2030. Perhitungan menggunakan laporan transaksi pada ruas tersebut dengan tanggal operasional 27 Januari 2030. Laporan ini memuat enam data durasi booth masing-masing sebesar 10 detik dan satu data durasi longbooth sebesar 2 detik. Jumlah data beserta total durasinya ditampilkan pada Tabel 3.5.

<!-- frozen: tabel-3-5 -->

Pada T1-C2, total durasi D dihitung dari enam data durasi booth dan satu data durasi longbooth yang tercantum pada Tabel 3.5.

<!-- frozen: eq-30-3-2-3-penyusunan- -->

Seluruh data durasi pada laporan tersebut bernilai non-null sehingga jumlah data yang dipakai adalah n = 7. Rata-rata durasi d̄ kemudian dihitung dengan membagi total durasi terhadap jumlah data tersebut.

<!-- frozen: eq-30-3-2-3-penyusunan--2 -->

Hasil rata-rata dibulatkan menjadi dua angka di belakang koma, yakni 8,86 detik, lalu diisikan pada atribut `average_transaction_duration`. Objek jawaban juga memuat identitas ruas, periode, dan satuan. Ringkasan expected result seluruh kasus beserta prompt dan expected result lengkap untuk semua tugas dan kasus disertakan pada Lampiran 1.
