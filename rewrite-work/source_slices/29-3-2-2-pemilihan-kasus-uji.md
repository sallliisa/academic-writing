### 3.2.2. Pemilihan Kasus Uji

Penelitian ini menggunakan 15 kasus dari sembilan jenis tugas, T1 hingga T9. Analisis transaksi dan lalu lintas dipilih untuk menguji kemampuan agen memilih laporan yang sesuai, menghitung rata-rata durasi transaksi, volume kendaraan, atau LHR, serta mengelompokkan hasil menurut periode atau golongan kendaraan.

Pada analisis insiden dan inspeksi, agen perlu menghubungkan informasi dari beberapa tabel. Data tindakan penanganan digunakan untuk menentukan status insiden, sedangkan item inspeksi yang rusak perlu dihubungkan dengan data aset agar ringkasan menunjukkan aset yang diperiksa.

Evaluasi SPM/SLA digunakan untuk menguji penerapan batas dan syarat dalam aturan bisnis. Agen membandingkan rata-rata durasi transaksi dengan batas indikator dan memeriksa apakah SLA berlaku untuk indikator tersebut pada ruas yang dianalisis. Pengujian juga mencakup penentuan status selama satu periode dan perbandingan status antara dua periode dengan menggunakan hasil evaluasi dari beberapa laporan.

Di T1, agen diminta untuk menghitung rata-rata durasi transaksi dari data durasi di dalam laporan. Di T1-C1, jumlah data durasi pada setiap laporan berbeda dan terdapat data durasi bernilai null. Rata-rata keseluruhan dihitung dengan membagi total durasi dari seluruh laporan dengan jumlah data durasi non-null. Di T1-C2, perhitungan menggunakan kedua jenis data durasi transaksi dalam HKA TROM, yaitu *booth* dan *longbooth*.

Di T2, agen diminta menghitung volume kendaraan dan LHR dalam periode yang tertulis di dalam prompt. LHR dihitung dengan membagi total volume kendaraan dengan jumlah hari kalender dalam periode tersebut, termasuk hari yang tidak memiliki laporan. Di T3, agen diminta menampilkan tren volume dan LHR bulanan berdasarkan golongan kendaraan. Perhitungan LHR menggunakan jumlah hari pada masing-masing bulan.

Pada T4, agen menentukan status insiden dari data tindakan penanganan yang ada. Insiden dinyatakan selesai jika memiliki minimal satu data tindakan dan nilai stage pada seluruh data tindakannya adalah 100. Nilai 50 dan null diperlakukan sebagai tindakan yang belum selesai.

T4-C1 mencakup empat insiden, dengan salah satunya tidak memiliki data tindakan. Tiga insiden lainnya masing-masing memiliki satu data tindakan bernilai 50, dua data tindakan bernilai 100, dan dua data tindakan dengan nilai 100 dan null.

Di T5, agen diminta menghitung berapa kali setiap penyebab kecelakaan tercantum dalam data. Satu kecelakaan dapat memiliki beberapa penyebab, dan setiap kemunculan penyebab dihitung, termasuk penyebab yang tercantum berulang kali.

Di T6, agen diminta merangkum jumlah item inspeksi yang rusak beserta rincian kategori kerusakan, prioritas perbaikan, dan aset yang diperiksa. Agen perlu mencocokkan setiap item dengan inspeksinya, lalu membaca identitas aset yang tercantum pada jadwal inspeksi tersebut. Di T6-C1, item inspeksi yang memiliki kategori kerusakan tetap dihitung sebagai item rusak meskipun prioritas perbaikannya kosong.

Di T7, agen perlu menentukan status SPM/SLA dengan membandingkan rata-rata durasi setiap gardu dengan batas indikator dan memeriksa apakah SLA berlaku untuk setiap indikator di ruas yang dianalisis. Di T7-C1, terdapat rata-rata durasi yang tepat pada batas indikator dan yang sedikit melebihi batas. Jika rata-rata durasi dibulatkan sebelum dibandingkan dengan batas, nilai yang sedikit melebihi batas dapat terlihat sama dengan batasnya. Di T7-C2, SLA hanya berlaku pada indikator ketiga, sedangkan di T7-C3 tidak ada SLA yang berlaku.

Di T8, agen perlu memeriksa status pemenuhan setiap indikator SPM/SLA pada seluruh laporan untuk menentukan statusnya selama periode yang diminta pada prompt. Di T8-C1, ada indikator yang terpenuhi pada satu laporan dan tidak terpenuhi pada laporan lain. Di T9, agen diminta membandingkan status pemenuhan setiap indikator SPM/SLA pada dua periode, lalu menentukan apakah statusnya tetap, membaik, atau memburuk. Tabel 3.3 menyajikan kondisi setiap kasus dan kemampuan analisis yang diuji.

<!-- frozen: tabel-3-3 -->
