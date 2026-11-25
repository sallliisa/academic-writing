### 3.2.3. Penyusunan Expected Result

*Expected result* untuk setiap kasus dihitung dari data yang sesuai dengan prompt berdasarkan aturan bisnis HKA TROM. Hasilnya ditulis dalam format JSON. *Expected result* yang sama digunakan pada semua pengulangan dan tidak dapat diakses oleh agen. Aturan bisnis untuk menghitung expected result dirangkum pada Tabel 3.4.

Laporan dipilih berdasarkan tanggal operasional dalam rentang tanggal pada *test case*, termasuk tanggal awal dan akhir. Untuk evaluasi SPM/SLA per laporan, laporan juga harus sesuai dengan ruas, gerbang, dan jadwal *shift* dalam prompt. Data durasi kemudian dikelompokkan menurut nomor gardu dalam masing-masing laporan untuk menghitung rata-rata durasi setiap gardu.

<!-- frozen: tabel-3-4 -->

Sebagai contoh, T1-C2 meminta rata-rata durasi transaksi di Ruas BINSTA selama 25–30 Januari 2030. Perhitungan menggunakan laporan transaksi dari ruas tersebut dengan tanggal operasional 27 Januari 2030. Laporan ini memiliki enam data durasi *booth* masing-masing 10 detik dan satu data durasi *longbooth* sebesar 2 detik. Tabel 3.5 menunjukkan jumlah data dan total durasinya.

<!-- frozen: tabel-3-5 -->

Pada T1-C2, total durasi D dihitung dari enam data durasi *booth* dan satu data durasi *longbooth* pada Tabel 3.5.

<!-- frozen: eq-30-3-2-3-penyusunan- -->

Seluruh data durasi bernilai non-null, sehingga jumlah data yang digunakan adalah n = 7. Rata-rata durasi d̄ dihitung dengan membagi total durasi tersebut dengan jumlah data.

<!-- frozen: eq-30-3-2-3-penyusunan--2 -->

Rata-rata tersebut dibulatkan menjadi dua angka desimal, yaitu 8,86 detik, dan nilainya disimpan pada atribut average_transaction_duration. Objek jawaban juga memuat identitas ruas, periode, dan satuan. Lampiran 1 berisi ringkasan *expected result* seluruh kasus serta *prompt* dan *expected result* lengkap untuk semua tugas dan kasus.
