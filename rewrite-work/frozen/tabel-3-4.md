**Tabel 3.4 Aturan Bisnis yang Digunakan dalam Pengujian**

| Analisis | Aturan bisnis | Jenis tugas |
| --- | --- | --- |
| Durasi transaksi | Total durasi dari data *booth* dan *longbooth* yang memiliki durasi non-null dibagi dengan jumlah data tersebut. | T1 |
| Volume dan LHR | LHR dihitung dengan membagi total volume kendaraan dengan jumlah hari kalender, termasuk tanggal awal, tanggal akhir, dan hari tanpa laporan. Pada ringkasan bulanan T3-C1, setiap bulan mencantumkan seluruh golongan kendaraan yang diminta. Golongan yang tidak memiliki baris data volume pada bulan tersebut tetap dicantumkan dengan volume nol. | T2–T3 |
| Status insiden | Insiden dinyatakan selesai jika memiliki minimal satu tindakan penanganan dan nilai stage pada seluruh tindakan tersebut adalah 100. | T4 |
| Penyebab kecelakaan | Hanya insiden dengan is_accident = true yang digunakan dalam perhitungan. Setiap penyebab pada insiden tersebut dihitung sesuai jumlah kemunculannya, termasuk penyebab yang tercantum berulang. | T5 |
| Kondisi inspeksi | Item inspeksi dengan kategori kerusakan non-null tetap dihitung meskipun prioritasnya kosong. | T6 |
| Kecepatan transaksi | Rata-rata durasi (detik) dihitung hanya dari data durasi *booth* untuk setiap gardu dalam satu laporan. Nilai sebelum pembulatan dibandingkan dengan batas kelima indikator SPM serta batas SLA jika berlaku. Batas dan operator pembanding mengikuti konfigurasi ruas dan indikator saat pengujian. Konfigurasi tersebut menentukan kapan SLA berlaku dan digunakan untuk semua periode. Jika ada gardu yang gagal memenuhi suatu indikator dalam salah satu laporan pada periode yang dianalisis, indikator tersebut dinyatakan gagal untuk periode itu. | T7–T9 |
