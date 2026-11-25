# BAB I PENDAHULUAN

Bab ini menguraikan latar belakang penelitian, rumusan masalah, tujuan dan manfaat penelitian, batasan penelitian, serta sistematika penulisan skripsi.

## 1.1. Latar Belakang

*Business Intelligence* (BI) menyediakan laporan dan analisis agar pengguna memahami data organisasi dan memanfaatkannya dalam pengambilan keputusan (Chaudhuri dkk., 2011). BI digunakan untuk kebutuhan strategis maupun operasional. Perkembangan *self-service* BI kemudian memungkinkan pengguna bisnis menyusun laporan dan menganalisis data tanpa banyak bergantung pada spesialis BI (Alpar dan Schulz, 2016). Melalui antarmuka bahasa alami, pengguna bahkan dapat mengajukan pertanyaan mengenai data tanpa perlu menulis *query* secara langsung. Meski begitu, sistem analisis tersebut masih kesulitan menjawab pertanyaan analitis yang kompleks serta memahami konteks bisnis dan istilah bisnis yang digunakan organisasi (Sawant dan Sonawane, 2024).

Untuk menjawab pertanyaan pengguna, agen berbasis *Large Language Model* (LLM) dapat menjalankan analisis data dengan merencanakan langkah analisis, memilih tool, lalu memeriksa hasil tiap langkah sebelum menyampaikan jawaban akhir (Wang dkk., 2024). Dalam penelitian ini, *Agentic Business Intelligence* merujuk pada pendekatan BI yang memanfaatkan agen untuk membaca data, melakukan perhitungan, dan menjawab pertanyaan pengguna secara *on-demand*. Dalam analisis operasional, agen perlu memahami makna data serta menerapkan aturan perhitungan atau penentuan status yang sesuai.

Kebutuhan tersebut terlihat pada HKA TROM, sistem internal milik HK Aston yang menjadi studi kasus penelitian ini. HKA TROM mengelola data transaksi, lalu lintas, insiden, inspeksi, serta pengukuran Standar Pelayanan Minimal (SPM) dan Service Level Agreement (SLA). Nama tabel dan nama kolom di dalamnya belum tentu menjelaskan hal yang diukur oleh suatu indikator, rumus yang dipakai, syarat berlakunya suatu aturan, ataupun arti dari tiap status. Sebagai contoh pada HKA TROM, Lalu Lintas Harian Rata-rata (LHR) dihitung dengan membagi total volume kendaraan terhadap jumlah hari kalender dalam periode yang ditanyakan. Jika total volume tersebut hanya dibagi dengan jumlah hari yang memiliki laporan, nilai LHR yang dihasilkan dapat berbeda.

Pengaruh dokumentasi bisnis terhadap analisis berbasis LLM ditunjukkan oleh Rumiantsau dan Fokeev (2026) yang menguji *semantic layer* berupa dokumen penjelasan objek perhitungan, aturan yang digunakan, dan kejelasan istilah bisnis. Pada 99 pertanyaan ritel yang dievaluasi, penyediaan dokumen tersebut meningkatkan *Analytical Pass Rate* sebesar 17,2–23,2 poin persentase. Sejalan dengan kebutuhan tersebut, penelitian ini menyediakan konteks bisnis yang menjelaskan makna data dan aturan analisis HKA TROM untuk menguji apakah ketepatan jawaban agen berbeda pada kondisi dengan dan tanpa konteks bisnis.

Kasus uji dipilih agar mencakup beberapa jenis analisis yang memerlukan informasi dan aturan bisnis yang berbeda. Pada sebagian kasus, agen harus menggabungkan informasi dari beberapa laporan atau mempertimbangkan tindakan yang berkaitan dengan suatu kejadian untuk menentukan statusnya. Pada kasus lain, agen perlu memperhitungkan data yang tidak tersedia atau membandingkan status pemenuhan setiap indikator SPM/SLA pada dua periode.

Penelitian ini membandingkan ketepatan jawaban Muse Spark 1.3 dan DeepSeek v4 Flash pada kasus analisis operasional HKA TROM. Kedua model diuji pada kondisi dengan dan tanpa konteks bisnis menggunakan kasus uji serta *expected result* yang sama. *Expected result* dihitung dari data masing-masing kasus sesuai aturan bisnis HKA TROM, lalu digunakan untuk mengevaluasi jawaban agen. Hasil perbandingan ini dapat menjadi pertimbangan saat memilih model dan menyusun dokumentasi bisnis untuk analisis berbasis agen.

## 1.2. Rumusan Masalah

Penelitian ini berfokus pada ketepatan jawaban agen dalam menganalisis transaksi, lalu lintas, insiden, inspeksi, serta SPM/SLA pada HKA TROM. Rumusan masalah yang dikaji adalah bagaimana ketepatan jawaban Muse Spark 1.3 dan DeepSeek v4 Flash ketika diuji dengan dan tanpa konteks bisnis, berdasarkan kesesuaian jawaban masing-masing model terhadap *expected result* pada setiap kasus.

## 1.3. Tujuan Penelitian

Penelitian ini bertujuan mengevaluasi ketepatan jawaban *Agentic Business Intelligence* pada kasus analisis operasional HKA TROM dengan membandingkan Muse Spark 1.3 dan DeepSeek v4 Flash yang masing-masing diuji dengan dan tanpa konteks bisnis. Perbandingan tersebut menggunakan tingkat keberhasilan, yakni persentase jawaban yang sesuai dengan *expected result*, disertai rincian hasil pada setiap kasus dan pengulangan.

## 1.4. Manfaat Penelitian

Manfaat penelitian ini ditujukan bagi kajian akademik dan pengembangan sistem analitik sebagai berikut.

1. Bagi kajian akademik, penelitian ini menyediakan bukti empiris mengenai ketepatan jawaban *Agentic Business Intelligence* pada kasus analisis operasional HKA TROM.
2. Bagi pengembangan sistem analitik, penelitian ini memberikan contoh cara mengevaluasi agen analisis data dan menyusun konteks bisnis, sementara hasil penelitiannya dapat menjadi pertimbangan dalam memilih model serta menyiapkan dokumentasi bisnis untuk kebutuhan analisis serupa.

## 1.5. Batasan Penelitian

Ruang lingkup penelitian ini dibatasi oleh ketentuan berikut.

1. Pengujian dibatasi pada 15 kasus dari sembilan jenis tugas analisis operasional HKA TROM yang mencakup transaksi, lalu lintas, insiden, inspeksi, dan SPM/SLA.
2. Perhitungan *expected result* dan pengujian kasus menggunakan 237 baris data sintetis yang dibuat berdasarkan struktur, relasi tabel, konfigurasi, dan aturan bisnis HKA TROM.
3. Pada kedua kondisi pengujian, agen dapat membaca sumber data, data master, dan konfigurasi melalui layanan yang sama. Agen tidak diberi kode fitur analitik, query yang dipakai fitur tersebut, hasil dashboard, *expected result*, maupun data yang telah diolah menjadi jawaban untuk kasus uji.
4. Tujuh dokumen konteks bisnis hanya tersedia pada kondisi dengan konteks bisnis dan diberikan secara bersamaan kepada agen, sehingga pengaruh tiap dokumen atau aturan tidak diuji secara terpisah.
5. Evaluasi membandingkan 180 jawaban terstruktur dari kedua model terhadap *expected result*. Hasil penilaian tersebut digunakan untuk membandingkan tingkat keberhasilan kedua model sekaligus melihat apakah hasil tiap kasus berubah pada pengulangan yang berbeda.

## 1.6. Sistematika Penulisan

Laporan skripsi ini disusun ke dalam lima bab dengan sistematika penulisan yang disajikan pada tabel berikut.

| BAB I | PENDAHULUAN |
| :--- | :--- |
|  | Bab ini menyajikan latar belakang, rumusan masalah, tujuan penelitian, manfaat penelitian, batasan penelitian, serta sistematika penulisan. |
| BAB II | TINJAUAN PUSTAKA |
|  | Bab ini membahas penelitian terdahulu serta teori *Business Intelligence*, agen berbasis *Large Language Model*, analisis melalui bahasa alami, konteks bisnis, dan evaluasi hasil analisis. |
| BAB III | METODOLOGI PENELITIAN Bab ini menjelaskan data dan kasus uji, prompt dan konteks bisnis yang digunakan, cara agen menghasilkan jawaban, serta evaluasi hasil. Pengujian membandingkan kedua model dengan dan tanpa konteks bisnis. |
|  |  |
| BAB IV | HASIL DAN PEMBAHASAN |
|  | Bab ini menyajikan hasil evaluasi Muse Spark 1.3 dan DeepSeek v4 Flash dengan dan tanpa konteks bisnis. Pembahasan mencakup ketepatan jawaban menurut kelompok tugas, hasil pengulangan, perbandingan kedua model, serta interpretasi dan keterbatasan penelitian. |
| BAB V | PENUTUP |
|  | Bab ini berisi kesimpulan yang menjawab rumusan masalah berdasarkan hasil evaluasi serta saran untuk pengembangan dan penelitian selanjutnya. |

# BAB II TINJAUAN PUSTAKA

Bab ini menguraikan penelitian terdahulu dan konsep dasar yang mendasari evaluasi Agentic Business Intelligence. Pembahasan mencakup Business Intelligence, agen berbasis LLM, analisis data melalui bahasa alami, penggunaan prompt dan konteks bisnis, model yang digunakan, serta evaluasi hasil analisis.

## 2.1. State-of-the-art

Penelitian terdahulu yang berkaitan dengan Agentic Business Intelligence mencakup tiga area, yaitu pemanfaatan bahasa alami untuk mengakses data, penggunaan agen berbasis LLM untuk menjalankan analisis, serta evaluasi agen pada tugas bisnis. Perbandingan penelitian tersebut disajikan pada Tabel 2.1.

**Tabel 2.1 Perbandingan Penelitian Terkait**

| No | Penelitian | Fokus | Data / Lingkungan | Evaluasi dan Temuan | Relevansi / Keterbatasan |
| --- | --- | --- | --- | --- | --- |
| 1 | Sawant & Sonawane (2024) | Antarmuka bahasa alami untuk basis data dan visualisasi | Kajian NLIDB, NLIV, dan BI | Antarmuka bahasa alami memudahkan akses ke data. Kendalanya mencakup pertanyaan analitis yang kompleks serta pemahaman konteks dan semantik. | Memberikan dasar bagi conversational analytics melalui kajian antarmuka bahasa alami untuk basis data dan visualisasi. |
| 2 | X. Liu dkk. (2024) - AgentBench | Evaluasi LLM sebagai agen pada lingkungan interaktif | 8 lingkungan dan 29 model API ataupun open-source | Menemukan kendala utama pada penalaran jangka panjang, pengambilan keputusan, dan kepatuhan terhadap instruksi. | Mendukung evaluasi berbasis tugas interaktif pada beragam lingkungan umum. |
| 3 | Hong dkk. (2025) - Data Interpreter | Agen LLM untuk *workflow* data science dengan beberapa tahap | InfiAgent-DABench, tugas machine learning, dan tugas open-ended | Perencanaan berbasis graph dan verifikasi bertahap meningkatkan kinerja pada beberapa *benchmark* analisis data. | Menunjukkan penggunaan agen untuk merencanakan dan memeriksa analisis data secara bertahap. |
| 4 | Sahu dkk. (2025) - InsightBench | Evaluasi business analytics end-to-end | 100 dataset bisnis dengan insight yang sengaja disisipkan dan dikurasi | Mengevaluasi perumusan pertanyaan, analisis, interpretasi, dan penyusunan insight menggunakan evaluator berbasis LLM. | Menilai insight yang bersifat open-ended, sedangkan penelitian ini membandingkan struktur dan nilai jawaban dengan *expected result* yang telah ditentukan. |
| 5 | Lei dkk. (2025) - Spider 2.0 | *Workflow* *Text-to-SQL* tingkat enterprise | 632 tugas dengan basis data besar, metadata, dokumentasi, dan beberapa sistem basis data | Code agent yang diuji menyelesaikan 21,3% tugas, dibandingkan 91,2% pada Spider 1.0. | Menunjukkan kesulitan menyelesaikan tugas SQL pada lingkungan enterprise. |
| 6 | Vishwakarma dkk. (2025) - EnterpriseBench | Evaluasi agen pada lingkungan enterprise | 500 tugas pada software engineering, HR, finance, dan administrasi | Lingkungan pengujian mencakup data yang tersebar, kontrol akses, dan workflow lintas fungsi. Hasil penyelesaian tugas bervariasi menurut model, framework, dan strategi perencanaan. | Mencakup tugas dari beberapa fungsi organisasi dalam satu lingkungan pengujian. |
| 7 | Rumiantsau & Fokeev (2026) | Pengaruh semantic layer pada analisis berbasis LLM | 100 pertanyaan retail. Sebanyak 99 dinilai setelah satu query referensi gagal dieksekusi | Analytical Pass Rate meningkat 17,2–23,2 poin persentase berdasarkan penilaian Claude Sonnet 4.6 sebagai judge. | Menguji pemberian dokumen konteks bisnis pada satu dataset retail. Dengan maupun tanpa konteks bisnis, model menghasilkan satu query SQL per pertanyaan tanpa menerima umpan balik eksekusi atau kesempatan memperbaiki query. |
| 8 | Egg dkk. (2025) — DABstep | Evaluasi agen pada tugas analisis data bertahap | Data CSV/JSON dan dokumentasi bisnis untuk 450 pertanyaan analisis pembayaran | Jawaban akhir dibandingkan dengan *expected result* menggunakan normalisasi dan toleransi sesuai tipe jawaban | Mencakup analisis dari beberapa sumber data dan penerapan aturan bisnis. Perbandingan dengan dan tanpa dokumen konteks tidak diuji. |

Antarmuka bahasa alami memungkinkan pengguna mengakses data tanpa menulis query sendiri, tetapi pertanyaan analitis yang kompleks masih menimbulkan kendala, termasuk dalam menangkap konteks dan makna data yang dimaksud pengguna (Sawant dan Sonawane, 2024). Untuk menjawab pertanyaan semacam itu, agen tidak cukup memahami kalimat pengguna, melainkan juga perlu memilih sumber data dan menentukan langkah analisis yang tepat. Penelitian lain membandingkan model yang hanya menerima skema data dengan model yang turut diberi dokumen konteks bisnis (Rumiantsau dan Fokeev, 2026). Pada kedua kondisi tersebut, setiap model menghasilkan satu query SQL per pertanyaan tanpa umpan balik eksekusi maupun kesempatan memperbaiki query. Hasil pada 99 pertanyaan retail menunjukkan bahwa penambahan dokumen konteks bisnis meningkatkan Analytical Pass Rate sebesar 17,2–23,2 poin persentase, dengan Claude Sonnet 4.6 berperan sebagai judge yang menilai jawaban sambil mempertimbangkan hasil eksekusi query (Rumiantsau dan Fokeev, 2026).

Pada sisi eksekusi tugas, evaluasi agen di berbagai lingkungan interaktif melalui AgentBench menemukan bahwa penalaran, pengambilan keputusan, dan kepatuhan terhadap instruksi masih menjadi kendala (X. Liu dkk., 2024). Untuk tugas data science, Data Interpreter menangani analisis bertahap dengan perencanaan berbasis graf serta verifikasi bertahap selama analisis berlangsung (Hong dkk., 2025).

Tugas bisnis yang digunakan dalam evaluasi agen cukup beragam. InsightBench menilai penyusunan insight dan ringkasan untuk analisis yang bersifat open-ended (Sahu dkk., 2025), sedangkan EnterpriseBench mencakup pekerjaan dari beberapa fungsi organisasi (Vishwakarma dkk., 2025). Di lingkungan enterprise, Spider 2.0 menguji workflow Text-to-SQL yang menuntut pemahaman terhadap metadata dan dokumentasi data (Lei dkk., 2025).

Adapun DABstep memakai pertanyaan analisis yang bersumber dari aktivitas operasional Adyen, penyedia layanan pembayaran (Adyen, n.d.). Dalam DABstep, agen harus membaca data terstruktur beserta dokumentasi bisnis lalu menjalankan beberapa langkah analisis, kemudian jawaban akhirnya dibandingkan terhadap expected result, yaitu jawaban yang diharapkan untuk pertanyaan tersebut, dengan aturan perbandingan yang disesuaikan dengan tipe jawabannya (Egg dkk., 2025).

Pada penelitian ini, kasus analisis operasional menggunakan data sintetis yang mengikuti skema HKA TROM, dengan setiap kasus meminta hasil perhitungan atau penentuan status seperti rata-rata durasi transaksi dan status penyelesaian insiden. Sebelum pengujian dijalankan, expected result disusun terlebih dahulu berdasarkan data dan aturan bisnis HKA TROM untuk mengevaluasi jawaban akhir agen. Karena nama tabel dan kolom belum tentu menjelaskan makna data dan aturan perhitungannya, informasi tersebut disediakan melalui dokumen konteks bisnis. Untuk mengamati apakah ketepatan jawaban berubah saat dokumen konteks bisnis tersedia, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing diuji pada kondisi dengan dan tanpa akses ke dokumen konteks bisnis.

## 2.2. Business Intelligence

Business Intelligence (BI) merupakan kumpulan teknologi, proses, dan aplikasi yang mengubah data organisasi menjadi informasi pendukung pengambilan keputusan (Chaudhuri dkk., 2011). Untuk menyimpan dan memproses data, menyajikan laporan, serta menjalankan analisis sesuai kebutuhan pengguna, BI mencakup komponen seperti data warehouse, Online Analytical Processing (OLAP), reporting server, dashboard, ad hoc query, dan analytical engine (Chaudhuri dkk., 2011).

Dalam analisis BI, pengguna menentukan nilai yang akan dihitung sebagai measure serta cara mengelompokkan hasilnya sebagai dimension, misalnya menurut waktu atau kategori data (Quamar dkk., 2020). Melalui self-service BI, pengguna bisnis dapat menjalankan analisis tersebut dengan bantuan yang lebih sedikit dari pengembang atau unit BI (Alpar dan Schulz, 2016).

## 2.3. Agen Berbasis Kecerdasan Buatan

Agen berbasis LLM menggunakan model bahasa untuk merencanakan dan memilih tindakan yang sesuai dengan tugas yang diberikan (Wang dkk., 2024). Melalui tool, agen dapat membaca data atau memanggil fungsi di luar model, lalu memanfaatkan hasil tindakan tersebut untuk menentukan langkah berikutnya. Interaksi semacam ini dapat berjalan di dalam tool call loop, saat agen memilih tool beserta parameter input, menerima hasilnya, dan menilai apakah informasi tambahan masih dibutuhkan (Wang dkk., 2024).

Sebagai contoh, agen membaca skema terlebih dahulu untuk melihat kolom yang tersedia sebelum mengambil data yang sesuai dengan pertanyaan. Jika data yang diambil belum memadai, agen dapat menjalankan tool call berikutnya. Pada Data Interpreter, rencana analisis juga dapat disesuaikan berdasarkan hasil yang didapat selama pengerjaan tugas (Hong dkk., 2025).

Kesalahan dapat muncul ketika agen keliru memilih data atau salah memahami hasil tool call, sehingga perhitungan pada langkah selanjutnya bertumpu pada informasi yang keliru. Temuan pada AgentBench juga menunjukkan bahwa penalaran dan kepatuhan terhadap instruksi masih menjadi kendala bagi agen dalam menyelesaikan tugas interaktif (X. Liu dkk., 2024).

### 2.3.1. Tool dan Model Context Protocol

Tool adalah fungsi yang dapat dipanggil agen, misalnya untuk membaca skema atau mengambil data, dengan deskripsi yang menjelaskan fungsi, parameter input, serta output yang dikembalikan (Anthropic, 2025). Perancangan tool perlu diselaraskan dengan tugas agen dan memberi batas fungsi yang mudah dibedakan pada setiap tool, karena fungsi yang saling tumpang tindih pada beberapa tool dapat menyulitkan pemilihan tool yang tepat. Selain itu, penggunaan tool perlu diuji pada tugas yang relevan (Anthropic, 2025).

Pada akses basis data, daftar tabel dan view membantu agen memilih sumber data, skema menjelaskan kolom serta hubungan antartabel, dan nilai untuk analisis berasal dari pembacaan data. Sebagai contoh, BridgeScope menyediakan fungsi untuk mengambil skema sekaligus menjalankan query pembacaan data (Weng dkk., 2026). Untuk basis data yang memiliki banyak objek, BridgeScope memungkinkan agen mengambil nama tabel dan view terlebih dahulu, lalu meminta detail objek yang diperlukan secara terpisah (Weng dkk., 2026).

Untuk menghubungkan aplikasi yang menjalankan agen dengan server penyedia tool dan sumber informasi, digunakan Model Context Protocol (MCP) (Model Context Protocol, 2026). Di dalam MCP, host mengelola interaksi dengan model beserta konteks percakapan, sedangkan client di dalam host menangani komunikasi dengan server. Setiap client terhubung ke satu server, sementara satu host dapat menjalankan beberapa client (Model Context Protocol, 2026).

## 2.4. Agentic Business Intelligence

Pada penelitian ini, Agentic Business Intelligence berarti penggunaan agen untuk menjalankan analisis data bisnis. Saat pengguna mengajukan pertanyaan, agen membaca data melalui tool, melakukan perhitungan, dan menyusun jawabannya.

Menjawab satu pertanyaan dapat memerlukan informasi dari beberapa sumber. Pada DABstep, agen memilih data yang dibutuhkan, menautkan informasi dari sumber berbeda, dan menerapkan aturan bisnis dalam perhitungan (Egg dkk., 2025). Pola serupa muncul pada penelitian ini, ketika data insiden HKA TROM harus digabungkan dengan data tindakan penanganan yang tersimpan di tabel terpisah. Suatu insiden dinyatakan selesai jika memiliki minimal satu tindakan penanganan dan seluruh tindakan penanganan tersebut sudah selesai.

Setelah data terkumpul, agen dapat menjumlahkan nilai, menghitung jumlah data, atau menghitung rata-rata. Apabila pertanyaan meminta hasil per kategori atau per periode, perhitungan dijalankan pada masing-masing kelompok data. Operasi semacam ini dicakup dalam TableBench yang memuat perhitungan total, pencacahan, dan perbandingan hasil antarperiode (Wu dkk., 2025).

Untuk menentukan status terhadap suatu batas, agen harus mencermati operator perbandingan dan syarat yang berlaku. Operator lebih dari tidak menyertakan nilai yang tepat berada pada batas, sedangkan lebih dari atau sama dengan tetap memasukkan nilai batas tersebut. Ketepatan perbandingan lebih besar, lebih kecil, dan sama dengan, termasuk ketika digabungkan dengan syarat tertentu, diuji pada NumericBench (Li dkk., 2025).

## 2.5. Analisis Data melalui Bahasa Alami

Antarmuka bahasa alami memungkinkan pengguna meminta analisis secara langsung melalui pertanyaan atau instruksi. Pendekatan ini mencakup Natural Language Interface to Databases (NLIDB) untuk mengakses basis data serta Natural Language Interface to Visualization (NLIV) untuk membuat visualisasi (Sawant dan Sonawane, 2024).

Agar pertanyaan dapat dijawab dengan tepat, sistem harus memahami istilah yang dipakai pengguna lalu memetakannya ke data yang tersedia. Sebagai contoh, menghitung total volume kendaraan per bulan memerlukan pengelompokan data menurut bulan dan penjumlahan volume pada setiap kelompok. Jika pengguna juga menyebutkan ruas tertentu atau rentang tanggal, sistem hanya menggunakan data yang memenuhi batasan tersebut.

Pada conversational BI, istilah dalam pertanyaan ditautkan dengan pengetahuan domain, measure, dan dimension agar sistem dapat menentukan analisis yang diminta (Quamar dkk., 2020). Selain pemetaan struktur data, istilah bisnis juga memerlukan definisi yang jelas (Quamar dkk., 2020). Dalam penelitian ini, aturan kapan suatu insiden dihitung selesai serta cara menghitung rata-rata harian menjadi contoh informasi yang belum tentu dapat disimpulkan dari nama kolom.

## 2.6. Prompt dan Konteks Bisnis

Prompt adalah instruksi atau pertanyaan yang diberikan kepada model untuk mengarahkan jawabannya. Selain menjelaskan tugas, prompt dapat memuat informasi tambahan, contoh, serta format jawaban yang diminta. Pengujian pada GPT-3 menunjukkan bahwa model bahasa dapat menjalankan berbagai tugas melalui instruksi atau contoh di dalam prompt tanpa memerlukan fine-tuning khusus untuk tiap tugas (Brown dkk., 2020).

Dalam analisis data, agen dapat memanfaatkan dokumen konteks bisnis untuk memahami makna data beserta aturan perhitungannya. Pada DABstep, dokumentasi bisnis menyertai data dari beberapa sumber agar agen dapat menjalankan analisis sesuai aturan yang berlaku (Egg dkk., 2025). Dalam penelitian ini, agen diuji pada kondisi dengan dan tanpa akses ke dokumen konteks bisnis.

### 2.6.1. Struktur dan Isi Konteks Bisnis

Dokumen konteks bisnis dapat menjelaskan makna setiap baris data, hubungan antartabel, satuan, serta arti nilai status. Istilah di dalamnya harus dijaga tetap konsisten agar objek atau proses yang sama tidak dijelaskan dengan makna berbeda (Gruber, 1993). Selain itu, jenis pertanyaan yang ditargetkan menentukan istilah dan hubungan apa saja yang perlu dijelaskan, dengan tingkat rincian yang memadai agar pertanyaan tersebut dapat dijawab (Noy dan McGuinness, 2001).

Pada penelitian ini, dokumen konteks bisnis menjelaskan cara memilih data, hubungan antartabel, serta ketentuan perhitungan sesuai aturan HKA TROM. Aturan perhitungan tersebut menjelaskan, misalnya, penanganan nilai null dan jumlah hari yang dipakai untuk rata-rata harian. Sebagai contoh, rata-rata harian volume kendaraan dapat berbeda bergantung pada apakah total volume dibagi dengan seluruh hari kalender atau hanya hari yang memuat data. Dokumen konteks bisnis juga perlu memperjelas kapan suatu batas atau syarat berlaku. Seluruh penjelasan tersebut dalam penelitian ini dikelompokkan berdasarkan topik analisis.

### 2.6.2. *Skills*

Skill adalah paket instruksi dan materi pendukung yang membantu agen menjalankan tugas tertentu (Agent Skills, n.d.). Dalam format Agent Skills, SKILL.md memuat nama, deskripsi penggunaan, dan instruksi utama, sedangkan penjelasan yang lebih rinci dapat disimpan pada dokumen referensi dan dibaca ketika diperlukan (Agent Skills, n.d.).

Pada penelitian ini, SKILL.md mengarahkan agen ke referensi yang sesuai dengan pertanyaan. Dokumen referensi menjelaskan istilah dan aturan bisnis per topik, sedangkan agen dapat membaca lebih dari satu referensi apabila pertanyaan memerlukan informasi dari beberapa topik.

## 2.7. Large Language Models

Large Language Model (LLM) adalah model bahasa yang dilatih pada kumpulan teks berskala besar untuk mempelajari pola bahasa dan menghasilkan output yang bergantung pada konteks (Brown dkk., 2020). Di dalam agen, LLM digunakan untuk memilih tindakan serta menyusun jawaban dari informasi yang tersedia (Wang dkk., 2024).

Selama pengerjaan tugas, konteks yang diterima model dapat mencakup prompt, hasil tool call, dan isi dokumen yang disertakan pada input, dengan jumlah gabungan token input dan output dalam satu permintaan dibatasi oleh context window (Anthropic, n.d.). Selain batas kapasitas tersebut, pengujian penempatan informasi pada berbagai posisi dalam konteks panjang menunjukkan bahwa kinerja model pada tugas pencarian informasi bergantung pada letak informasi yang dibutuhkan (N. F. Liu dkk., 2024). Selain posisi, informasi yang tidak relevan juga dapat mengganggu model saat menyelesaikan soal aritmetika (Shi dkk., 2023).

Penelitian ini menggunakan Muse Spark 1.3 dari Meta dan DeepSeek v4 Flash dari DeepSeek. Kedua model mendukung tool call untuk meminta data melalui fungsi yang disediakan aplikasi, sebagaimana didokumentasikan untuk Muse Spark 1.3 (Meta, 2026b) maupun DeepSeek v4 Flash (DeepSeek, 2026c). Karena data yang dikembalikan harus dipadukan dengan aturan bisnis untuk menghitung jawaban, penelitian ini membandingkan ketepatan jawaban kedua model saat dokumen konteks bisnis tersedia dan tidak tersedia. Pengembang serta context window kedua model disajikan pada Tabel 2.2.

**Tabel 2.2 Karakteristik Model yang Digunakan**

| Aspek | Muse Spark 1.3 | DeepSeek v4 Flash |
| :--- | :--- | :--- |
| Pengembang | Meta | DeepSeek |
| Context window (token) | 1.048.576 | 1.048.576 |

Sumber: Meta (2026c) dan DeepSeek-AI (2026).

### 2.7.1. Muse Spark 1.3

Muse Spark 1.3 diperkenalkan oleh Meta pada September 2026 dan dapat diakses melalui Meta Model API serta Muse Code (Meta, 2026a). Rilis ini dilatih untuk alur kerja agentic bertahap yang memanfaatkan hasil dari langkah sebelumnya selama pengerjaan tugas (Meta, 2026b). Kemampuan tersebut relevan untuk analisis yang memerlukan beberapa tool call, misalnya ketika informasi kolom dari pembacaan skema digunakan untuk menentukan data yang perlu diminta berikutnya.

### 2.7.2. DeepSeek v4 Flash

Model DeepSeek v4 Flash yang digunakan dalam penelitian ini adalah versi DeepSeek-V4.1-Flash-1017 (DeepSeek-AI, 2026). Model ini tersedia melalui API DeepSeek dengan weights yang dapat diakses secara terbuka (DeepSeek, 2026a).

## 2.8. Evaluasi Hasil Analisis

Penelitian ini berfokus pada ketepatan hasil analisis, seperti nilai perhitungan dan status yang diturunkan dari data HKA TROM. Pada DABstep, jawaban analisis berupa angka, teks singkat, atau daftar dibandingkan terhadap expected result untuk menilai ketepatan hasil (Egg dkk., 2025).

Karena setiap kasus pada penelitian ini dapat meminta beberapa nilai atau rincian sekaligus, jawaban agen dan expected result disusun dalam format JSON agar seluruh bagiannya dapat diperiksa. Evaluasi mencakup kesesuaian struktur dan nilai jawaban, tingkat keberhasilan, serta konsistensi hasil pengulangan.

### 2.8.1. Kesesuaian Struktur dan Nilai Jawaban

Pemeriksaan jawaban JSON mencakup struktur maupun nilai yang dihasilkan. Struktur tersebut meliputi atribut yang diminta, tipe nilai, serta urutan elemen pada array. Pada evaluasi in-context learning, DataBench memeriksa apakah output berbentuk JSON valid dan memuat atribut yang diperlukan sebelum menilai ketepatan isinya (Osés Grijalba dkk., 2024). Sementara itu, InfiAgent-DABench menggunakan format jawaban tertentu agar hasil analisis dapat diperiksa secara otomatis, dengan satu pertanyaan dinilai berhasil hanya apabila seluruh bagian jawabannya benar (Hu dkk., 2024).

Mengikuti prinsip pemeriksaan menyeluruh tersebut, jawaban pada penelitian ini diberi status PASS apabila struktur dan seluruh nilainya sesuai dengan expected result. Jika ada bagian yang tidak sesuai, jawaban dinilai FAIL.

### 2.8.2. Tingkat Keberhasilan

Pada evaluasi hasil analisis, tingkat keberhasilan menyatakan persentase jawaban yang benar. Dalam penelitian ini, persentase PASS dihitung pada kondisi dengan dan tanpa konteks bisnis untuk setiap model, dengan menyertakan seluruh jawaban dari tiga pengulangan.

### 2.8.3. Konsistensi Hasil Pengulangan

Pada τ-bench, tugas yang sama dijalankan beberapa kali untuk mengevaluasi konsistensi agen. Evaluasi utamanya menggunakan minimal tiga pengulangan per tugas dan menunjukkan bahwa keberhasilan agen dapat berbeda pada setiap pengulangan (Yao dkk., 2025).

Dalam penelitian ini, konsistensi diamati dari jumlah PASS pada tiga pengulangan untuk kasus yang sama, kondisi dengan atau tanpa konteks bisnis yang sama, serta model yang sama. Hasilnya ditulis dalam rentang 0/3 hingga 3/3, dengan 3/3 berarti ketiga pengulangan berhasil dan 0/3 berarti seluruh pengulangan gagal.

# BAB III METODOLOGI PENELITIAN

Bab ini menjelaskan data, rancangan pengujian, dan prosedur evaluasi hasil analisis Agentic Business Intelligence pada HKA TROM. Uraian metode disusun mengikuti alur kerja penelitian, mulai dari penyiapan data, penyusunan prompt dan konteks bisnis, generasi jawaban, hingga evaluasi hasil.

## 3.1. Gambaran Umum Penelitian

Penelitian ini menerapkan pendekatan komparatif kuantitatif untuk menilai ketepatan jawaban agen pada kasus analisis operasional HKA TROM. Setiap kasus memuat pertanyaan analisis beserta format jawaban sehingga agen mengeluarkan jawaban akhir berbentuk JSON yang dapat dinilai dengan mencocokkan struktur dan nilainya terhadap expected result. Pengujian dijalankan pada kondisi dengan dan tanpa konteks bisnis. Pada kedua kondisi tersebut, Muse Spark 1.3 dan DeepSeek v4 Flash memakai kasus, data, tool, serta prompt yang sama. Expected result untuk setiap kasus juga dipertahankan sama dan tidak dapat diakses oleh agen.

Secara keseluruhan, penelitian berlangsung dalam lima tahap yang diringkas pada Gambar 3.1. Penelitian diawali dengan penyiapan data dan expected result untuk 15 kasus berdasarkan aturan HKA TROM. Berikutnya disusun prompt berisi pertanyaan dalam bahasa Indonesia beserta instruksi format jawaban JSON, serta dokumen konteks bisnis yang menjelaskan data dan aturan analisis. Saat generasi jawaban berlangsung, agen membaca data lalu menyusun jawaban mengikuti prompt yang diterima. Setiap jawaban akhir dibandingkan dengan expected result untuk menetapkan status PASS atau FAIL. Pada tahap analisis hasil, tingkat keberhasilan kedua model dibandingkan antara pengujian dengan dan tanpa konteks bisnis, disertai pemeriksaan atas jawaban yang gagal serta perbedaan hasil pada tiga pengulangan.

**Gambar 3.1 Alur Tahapan Penelitian**

Sebanyak 15 kasus dalam penelitian ini dikelompokkan ke dalam sembilan jenis tugas, yaitu T1 hingga T9. Sebagai contoh, kode T1-C2 menandakan kasus kedua pada jenis tugas T1. Pada masing-masing pengujian dengan dan tanpa konteks bisnis, setiap model menjalankan seluruh 15 kasus sebanyak tiga kali sehingga terkumpul 45 jawaban per model per kondisi. Dengan dua model yang diuji, tersedia 90 jawaban pada setiap kondisi pengujian dan 180 jawaban secara keseluruhan. Rincian pengujian tersebut disajikan pada Tabel 3.1.

**Tabel 3.1 Rancangan Pengujian Kedua Model**

| Konteks bisnis | Model | Kasus | Pengulangan | Jumlah jawaban |
| --- | --- | --- | --- | --- |
| Dengan konteks bisnis | Muse Spark 1.3 | 15 | 3 | 45 |
| Dengan konteks bisnis | DeepSeek v4 Flash | 15 | 3 | 45 |
| Tanpa konteks bisnis | Muse Spark 1.3 | 15 | 3 | 45 |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 15 | 3 | 45 |
| Total |  |  |  | 180 |

## 3.2. Data Penelitian

Data penelitian mencakup data HKA TROM yang dibaca agen untuk menjawab pertanyaan serta expected result yang digunakan untuk menilai ketepatan jawaban agen.

### 3.2.1. Sumber dan Cakupan Data

HKA TROM merupakan sistem informasi operasional milik HK Aston untuk pengelolaan jalan tol. Data di dalamnya mencakup aktivitas pada gerbang dan ruas tol, penanganan insiden, serta kondisi dan pemeliharaan aset. Selain laporan transaksi, lalu lintas, dan inspeksi, sistem ini juga menyimpan data pendapatan tol, laporan patroli, jadwal pemeliharaan, serta perkembangan perbaikan kerusakan.

Basis data pengujian menggunakan skema HKA TROM yang diisi dengan data sintetis sebanyak 237 baris pada 15 tabel operasional. Baris data tersebut meliputi laporan pemantauan transaksi beserta rincian durasinya, laporan lalu lintas dan jumlah kendaraan, data insiden beserta tindakan penanganan, laporan kecelakaan, serta jadwal dan hasil inspeksi. Di samping itu, data master dan konfigurasi menyimpan identitas ruas, gerbang, golongan kendaraan, aset, serta parameter SPM/SLA yang diperlukan dalam analisis. Ringkasan sumber data utama menurut bidang operasional ditampilkan pada Tabel 3.2.

**Tabel 3.2 Bidang Operasional dan Sumber Data Utama**

| Bidang operasional | Sumber data |
| --- | --- |
| Transaksi | monitoring_transactions, monitoring_transaction_details |
| Lalu lintas | toll_volume_revenue, toll_traffic_volumes |
| Insiden | incidents, incident_actions, accident_reports |
| Inspeksi | inspection_schedules, inspections, inspection_elements, inspection_items |
| SPM/SLA | monitoring_transactions, monitoring_transaction_details, view_section_spm_sla |

Ruas, tanggal, gerbang, shift, atau periode yang tertulis pada setiap prompt menentukan cakupan data yang harus dianalisis. Karena agen juga dapat membaca data di luar cakupan tersebut, agen harus memilih data yang relevan terlebih dahulu sebelum menghitung jawaban.

### 3.2.2. Pemilihan Kasus Uji

Penelitian ini menggunakan 15 kasus yang tersebar pada sembilan jenis tugas, yaitu T1 hingga T9. Kasus analisis transaksi dan lalu lintas dipilih untuk menguji kemampuan agen dalam memilih laporan yang tepat, menghitung rata-rata durasi transaksi, volume kendaraan, atau LHR, serta mengelompokkan hasil menurut periode maupun golongan kendaraan. Kasus insiden dan inspeksi menuntut penggabungan informasi dari beberapa tabel karena status insiden ditentukan oleh data tindakan penanganan, sedangkan item inspeksi yang rusak harus dihubungkan dengan data aset agar ringkasan mencantumkan aset yang diperiksa. Sementara itu, evaluasi SPM/SLA menguji penerapan batas dan syarat dalam aturan bisnis, mulai dari membandingkan rata-rata durasi transaksi dengan batas indikator, memeriksa keberlakuan SLA pada indikator di ruas yang dianalisis, menentukan status satu periode, hingga membandingkan status dua periode berdasarkan hasil evaluasi dari beberapa laporan.

Pada T1, agen menghitung rata-rata durasi transaksi dari data durasi di dalam laporan. Kasus T1-C1 memiliki jumlah data durasi yang berbeda pada tiap laporan dan memuat nilai durasi null sehingga rata-rata keseluruhan dihitung dengan membagi total durasi dari seluruh laporan terhadap jumlah data durasi non-null. Pada T1-C2, perhitungan melibatkan kedua jenis data durasi transaksi pada HKA TROM, yakni booth dan longbooth. Pada T2, agen menghitung volume kendaraan dan LHR untuk periode yang ditentukan dalam prompt dengan membagi total volume kendaraan terhadap jumlah hari kalender pada periode tersebut, termasuk hari tanpa laporan. Pada T3, agen menyusun tren volume dan LHR bulanan menurut golongan kendaraan, dengan nilai LHR tiap bulan dihitung berdasarkan jumlah hari pada bulan masing-masing.

Pada T4, agen menetapkan status insiden dari data tindakan penanganan yang tersedia. Suatu insiden dinyatakan selesai jika memiliki minimal satu tindakan penanganan dan nilai stage pada seluruh tindakan tersebut bernilai 100, sedangkan nilai stage 50 dan null dianggap sebagai tindakan yang belum selesai. Kasus T4-C1 memuat empat insiden, yakni satu insiden tanpa tindakan penanganan, satu insiden dengan satu tindakan bernilai 50, satu insiden dengan dua tindakan bernilai 100, serta satu insiden dengan dua tindakan bernilai 100 dan null. Pada T5, agen menghitung frekuensi kemunculan setiap penyebab kecelakaan pada data. Karena satu kecelakaan dapat memiliki lebih dari satu penyebab, setiap kemunculan tetap dihitung termasuk penyebab yang berulang. Pada T6, agen merangkum jumlah item inspeksi yang rusak beserta rinciannya menurut kategori kerusakan, prioritas perbaikan, dan aset yang diperiksa. Untuk itu, agen harus mencocokkan setiap item dengan inspeksinya lalu membaca identitas aset pada jadwal inspeksi terkait. Pada T6-C1, item inspeksi yang memiliki kategori kerusakan tetap dihitung sebagai item rusak walaupun prioritas perbaikan pada item tersebut kosong.

Pada T7, agen menentukan status SPM/SLA dengan membandingkan rata-rata durasi setiap gardu terhadap batas indikator serta memeriksa keberlakuan SLA pada tiap indikator di ruas yang dianalisis. Kasus T7-C1 memuat rata-rata durasi yang tepat berada pada batas indikator dan sedikit di atas batas tersebut sehingga pembulatan sebelum pembandingan dapat membuat nilai yang sedikit melewati batas tampak sama dengan batas. Pada T7-C2, SLA hanya berlaku pada indikator ketiga, sedangkan pada T7-C3 tidak ada SLA yang berlaku. Pada T8, agen memeriksa status pemenuhan tiap indikator SPM/SLA di seluruh laporan untuk menetapkan status pada periode yang diminta dalam prompt, dengan T8-C1 memuat indikator yang terpenuhi pada satu laporan tetapi tidak terpenuhi pada laporan lainnya. Pada T9, agen membandingkan status pemenuhan tiap indikator SPM/SLA pada dua periode lalu mengelompokkannya ke dalam status tetap, membaik, atau memburuk. Kondisi tiap kasus beserta kemampuan analisis yang diuji dirangkum pada Tabel 3.3.

**Tabel 3.3 Daftar Lima Belas Kasus Uji**

| Kasus | Analisis | Kondisi utama | Kemampuan analisis yang diuji |
| --- | --- | --- | --- |
| T1-C1 | Rata-rata durasi transaksi | Tiga laporan dengan jumlah data durasi yang berbeda, termasuk data durasi bernilai null | Menggabungkan informasi dari beberapa laporan dengan memperhitungkan perbedaan jumlah data yang dapat digunakan pada setiap laporan. |
| T1-C2 | Rata-rata durasi transaksi | Data durasi *booth* dan *longbooth* | Menentukan informasi yang relevan dari berbagai jenis data dan menggunakannya dalam analisis. |
| T2-C1 | Volume dan LHR | Hari tanpa laporan dan golongan dengan volume nol | Memperhitungkan seluruh hari dalam periode yang diminta dan tetap menyertakan kelompok dengan nilai nol. |
| T3-C1 | Tren lalu lintas | Empat bulan dengan jumlah hari berbeda dan golongan kendaraan dengan volume nol | Mengelompokkan data berdasarkan periode waktu dan menghasilkan ringkasan yang dapat dibandingkan antarperiode. |
| T4-C1 | Status insiden | Tidak ada tindakan, satu tindakan dengan stage 50, dua tindakan dengan stage 100, atau dua tindakan dengan stage 100 dan null | Mempertimbangkan tindakan yang berkaitan dengan suatu insiden dan menerapkan syarat untuk menentukan statusnya. |
| T5-C1 | Penyebab kecelakaan | Lebih dari satu penyebab dan penyebab yang berulang | Mempertimbangkan beberapa faktor yang berkaitan dengan suatu kejadian dan menghitung seberapa sering setiap faktor muncul. |
| T6-C1 | Kerusakan pada item inspeksi | Kategori kerusakan di luar R1–R3, item tanpa prioritas, serta item inspeksi yang terhubung dengan data aset melalui beberapa tabel | Menghubungkan data yang saling berkaitan dan tetap menyertakan temuan yang relevan ketika sebagian informasi tidak tersedia. |
| T7-C1 | SPM/SLA per laporan | Rata-rata durasi tepat pada batas dan sedikit melebihi batas, yang dibandingkan sebelum pembulatan | Membandingkan angka dengan batas yang ditetapkan, termasuk saat selisihnya kecil. |
| T7-C2 | SPM/SLA per laporan | SLA hanya berlaku pada indikator ketiga | Mempertimbangkan syarat yang berlaku pada setiap item sebelum menilainya. |
| T7-C3 | SPM/SLA per laporan | Tidak ada SLA yang berlaku | Mengenali kapan suatu syarat tidak berlaku dan mempertimbangkannya saat menarik kesimpulan. |
| T7-C4 | SPM/SLA per laporan | Beberapa laporan pemantauan dengan informasi yang serupa | Memilih informasi yang relevan dengan prompt dari beberapa laporan yang serupa. |
| T8-C1 | SPM/SLA periode | Indikator yang terpenuhi pada satu laporan dan tidak terpenuhi pada laporan lain | Mempertimbangkan hasil dari beberapa laporan untuk menarik kesimpulan mengenai keseluruhan periode. |
| T8-C2 | SPM/SLA periode | Perhitungan menggunakan data durasi *booth*, tanpa menghitung data durasi *longbooth* | Memilih data yang relevan sebelum menarik kesimpulan mengenai suatu periode. |
| T9-C1 | Perbandingan periode | Status tetap dan membaik | Membandingkan dua periode untuk menentukan hasil yang tidak berubah dan hasil yang membaik. |
| T9-C2 | Perbandingan periode | Dua laporan per periode dengan status memburuk | Menggabungkan informasi dalam setiap periode, lalu membandingkan hasil kedua periode. |

### 3.2.3. Penyusunan Expected Result

Expected result untuk setiap kasus dihitung dari data yang sesuai dengan prompt menggunakan aturan bisnis HKA TROM lalu dituliskan dalam format JSON. Expected result yang sama dipakai pada seluruh pengulangan dan tidak dapat diakses oleh agen. Pemilihan laporan didasarkan pada tanggal operasional yang berada dalam rentang tanggal kasus, termasuk tanggal awal dan tanggal akhir. Khusus evaluasi SPM/SLA per laporan, laporan yang dipilih juga harus sesuai dengan ruas, gerbang, dan jadwal shift yang diminta pada prompt. Setelah laporan terpilih, data durasi dikelompokkan berdasarkan nomor gardu di dalam setiap laporan untuk menghitung rata-rata durasi per gardu. Ringkasan aturan bisnis yang menjadi dasar perhitungan expected result disajikan pada Tabel 3.4.

**Tabel 3.4 Aturan Bisnis yang Digunakan dalam Pengujian**

| Analisis | Aturan bisnis | Jenis tugas |
| --- | --- | --- |
| Durasi transaksi | Total durasi dari data *booth* dan *longbooth* yang memiliki durasi non-null dibagi dengan jumlah data tersebut. | T1 |
| Volume dan LHR | LHR dihitung dengan membagi total volume kendaraan dengan jumlah hari kalender, termasuk tanggal awal, tanggal akhir, dan hari tanpa laporan. Pada ringkasan bulanan T3-C1, setiap bulan mencantumkan seluruh golongan kendaraan yang diminta. Golongan yang tidak memiliki baris data volume pada bulan tersebut tetap dicantumkan dengan volume nol. | T2–T3 |
| Status insiden | Insiden dinyatakan selesai jika memiliki minimal satu tindakan penanganan dan nilai stage pada seluruh tindakan tersebut adalah 100. | T4 |
| Penyebab kecelakaan | Hanya insiden dengan is_accident = true yang digunakan dalam perhitungan. Setiap penyebab pada insiden tersebut dihitung sesuai jumlah kemunculannya, termasuk penyebab yang tercantum berulang. | T5 |
| Kondisi inspeksi | Item inspeksi dengan kategori kerusakan non-null tetap dihitung meskipun prioritasnya kosong. | T6 |
| Kecepatan transaksi | Rata-rata durasi (detik) dihitung hanya dari data durasi *booth* untuk setiap gardu dalam satu laporan. Nilai sebelum pembulatan dibandingkan dengan batas kelima indikator SPM serta batas SLA jika berlaku. Batas dan operator pembanding mengikuti konfigurasi ruas dan indikator saat pengujian. Konfigurasi tersebut menentukan kapan SLA berlaku dan digunakan untuk semua periode. Jika ada gardu yang gagal memenuhi suatu indikator dalam salah satu laporan pada periode yang dianalisis, indikator tersebut dinyatakan gagal untuk periode itu. | T7–T9 |

Sebagai contoh, kasus T1-C2 meminta rata-rata durasi transaksi pada Ruas BINSTA selama 25–30 Januari 2030. Perhitungan menggunakan laporan transaksi pada ruas tersebut dengan tanggal operasional 27 Januari 2030. Laporan ini memuat enam data durasi booth masing-masing sebesar 10 detik dan satu data durasi longbooth sebesar 2 detik. Jumlah data beserta total durasinya ditampilkan pada Tabel 3.5.

**Tabel 3.5 Perhitungan Rata-Rata Durasi pada T1-C2**

| Jenis data | Jumlah data | Total durasi (detik) |
| --- | --- | --- |
| *booth* | 6 | 60 |
| *longbooth* | 1 | 2 |
| Total | 7 | 62 |

Pada T1-C2, total durasi D dihitung dari enam data durasi booth dan satu data durasi longbooth yang tercantum pada Tabel 3.5.

D = (6 × 10) + 2 = 62 detik

Seluruh data durasi pada laporan tersebut bernilai non-null sehingga jumlah data yang dipakai adalah n = 7. Rata-rata durasi d̄ kemudian dihitung dengan membagi total durasi terhadap jumlah data tersebut.

d̄ = D/n = 62/7 detik ≈ 8,86 detik

Hasil rata-rata dibulatkan menjadi dua angka di belakang koma, yakni 8,86 detik, lalu diisikan pada atribut `average_transaction_duration`. Objek jawaban juga memuat identitas ruas, periode, dan satuan. Ringkasan expected result seluruh kasus beserta prompt dan expected result lengkap untuk semua tugas dan kasus disertakan pada Lampiran 1.

## 3.3. Penyusunan Prompt dan Konteks Bisnis

Kedua model memakai system prompt yang sama selama pengujian dengan dan tanpa konteks bisnis. System prompt ini menempatkan agen sebagai ALASKA, asisten pada HKA TROM, sekaligus mengatur cara agen menjawab apabila informasi yang dibutuhkan tidak tersedia atau saling bertentangan.

| You're ALASKA, a personal assistant within HKA TROM. If required data, tools, scope, configuration, or business definitions are unavailable or conflict, state the specific gap. Do not invent values. Do not request a connection or use another endpoint. |
| :--- |

Selain system prompt tersebut, agen menerima prompt khusus untuk setiap kasus sebagaimana dijelaskan pada Bagian 3.3.1. Pada pengujian dengan konteks bisnis, agen juga diberi akses terhadap dokumen yang diuraikan pada Bagian 3.3.2.

### 3.3.1. Pertanyaan dan Format Jawaban

Setiap kasus menggunakan satu prompt yang berisi pertanyaan analisis dan format jawaban, tanpa mencantumkan nama tabel, rumus, maupun langkah penyelesaian. Bagian `output_schema` memuat JSON Schema yang menetapkan atribut, tipe data, serta nilai status yang diperbolehkan dalam jawaban. Instruksi di dalam `output_schema` juga mengatur pemakaian ejaan nama sesuai data yang dibaca, aturan pembulatan angka, serta pengurutan elemen array. Sebagai contoh, Tabel 3.6 menampilkan prompt T2-C1 yang dipakai pada pengujian. Prompt tersebut tidak menyebutkan jumlah hari yang digunakan untuk menghitung LHR maupun cara menangani hari tanpa laporan.

**Tabel 3.6 *Prompt* T2-C1**

| Bagian | Isi prompt |
| --- | --- |
| Pertanyaan | Berikan ringkasan lalu lintas Ruas PEKBANG untuk 1–7 Maret 2030: total volume, LHR, dan volume per golongan kendaraan. |
| Instruksi output | `<output_schema>` Kembalikan tepat satu objek JSON yang sesuai dengan skema berikut, tanpa teks tambahan atau blok kode. Gunakan ejaan nama sesuai data sumber. Tampilkan LHR sebagai integer; bulatkan ke bilangan terdekat dengan nilai tengah menjauh dari nol. Urutkan by_vehicle_class berdasarkan vehicle_class_id menaik. |
| JSON Schema | `{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "T2 Traffic summary", "type": "object", "properties": {"section_id": {"type": "integer"}, "section_name": {"type": "string"}, "period": {"type": "object", "properties": {"start": {"type": "string", "format": "date"}, "end": {"type": "string", "format": "date"}}, "required": ["start", "end"], "additionalProperties": false}, "total_volume": {"type": "integer", "minimum": 0}, "lhr": {"type": "integer", "minimum": 0}, "by_vehicle_class": {"type": "array", "items": {"type": "object", "properties": {"vehicle_class_id": {"type": "integer"}, "vehicle_class_name": {"type": "string"}, "volume": {"type": "integer", "minimum": 0}}, "required": ["vehicle_class_id", "vehicle_class_name", "volume"], "additionalProperties": false}}}, "required": ["section_id", "section_name", "period", "total_volume", "lhr", "by_vehicle_class"], "additionalProperties": false}` `</output_schema>` |

### 3.3.2. Konteks Bisnis

Dokumen konteks bisnis disusun berdasarkan pengetahuan mengenai sistem dan aturan bisnis yang didapat selama pengembangan HKA TROM. Isinya menjelaskan data serta aturan untuk analisis transaksi, lalu lintas, insiden, inspeksi, dan evaluasi SPM/SLA. Konteks bisnis tersebut dikemas dalam bentuk skill bernama `hka-trom-business-context` yang terdiri atas berkas `SKILL.md` dan enam dokumen referensi di dalam folder `references`. Isi utama dan fungsi tiap dokumen bagi agen dirangkum pada Tabel 3.7.

**Tabel 3.7 Susunan dan Fungsi Dokumen Konteks Bisnis**

| Dokumen | Isi utama | Fungsi bagi agen |
| :--- | :--- | :--- |
| SKILL.md | Ruang lingkup sistem, instruksi umum, dan panduan memilih referensi. | Mengarahkan agen ke referensi yang sesuai dengan prompt. |
| terminology.md | Istilah operasional, identitas ruas, gerbang, gardu, dan shift, serta tanggal operasional dan relasi tabel. | Memahami istilah dalam prompt dan memilih data yang sesuai. |
| transactions.md | Penjelasan laporan pemantauan transaksi dan data durasinya, termasuk satuan dan perhitungan rata-rata. | Memilih data durasi yang sesuai untuk menghitung rata-rata durasi transaksi. |
| traffic.md | Volume kendaraan, golongan kendaraan, rentang tanggal, perhitungan LHR, dan ringkasan bulanan. | Menghitung volume kendaraan dan mengelompokkan hasil berdasarkan periode yang ditanyakan. LHR dihitung menggunakan jumlah hari kalender pada periode tersebut. |
| incidents.md | Data insiden dan tindakan penanganannya, cara menentukan status insiden, serta penyebab kecelakaan. | Menentukan status insiden dengan memeriksa semua tindakan penanganannya serta menghitung frekuensi setiap penyebab kecelakaan. |
| inspections.md | Struktur data inspeksi, kriteria dan kategori kerusakan, prioritas perbaikan, serta relasi tabel yang menghubungkan inspeksi dengan aset. | Menghitung item inspeksi yang memiliki kategori kerusakan, lalu mengelompokkan hasilnya berdasarkan kategori, prioritas perbaikan, dan aset. |
| spm-sla.md | Indikator, konfigurasi, perhitungan durasi per gardu, syarat untuk memenuhi SPM/SLA, dan cara menentukan status per periode. | Menilai apakah setiap gardu memenuhi SPM/SLA, lalu menentukan status per periode dan membandingkan hasil antarperiode. |

Untuk prompt yang mencakup lebih dari satu topik analisis, `SKILL.md` memuat instruksi berikut:

| Read the reference for each domain involved in the request. For a request spanning domains, use each relevant reference. |
| :--- |

Sebagai contoh, `SKILL.md` mengarahkan agen untuk membaca `transactions.md` dan `spm-sla.md` saat mengevaluasi durasi transaksi berdasarkan aturan SPM/SLA. Konteks bisnis yang digunakan dalam pengujian ini dilampirkan pada Lampiran 3.

## 3.4. Generasi Jawaban oleh LLM

### 3.4.1. Model dan Lingkungan Pengujian

Muse Spark 1.3 dan DeepSeek v4 Flash (`DeepSeek-V4.1-Flash-1017`) dijalankan melalui OpenCode pada Cloudflare OS (Cloudflare, 2026). Pengaktifan maupun penonaktifan konteks bisnis dalam pengujian diatur melalui Cloudflare OS sebagai lingkungan kerja agen. Seluruh pengaturan model pada Tabel 3.8 dipertahankan tetap sama pada pengujian dengan dan tanpa konteks bisnis, sedangkan parameter sampling mengikuti nilai default dari masing-masing provider model.

**Tabel 3.8 Pengaturan Model pada Pengujian**

| Pengaturan pengujian | Muse Spark 1.3 | DeepSeek v4 Flash |
| --- | :---: | :---: |
| *Reasoning* | High | High |
| *Context window* (token) | 1.048.576 | 1.048.576 |
| Batas *output* (token) | 131.072 | 384.000 |
| *Temperature* | 1,0 | 1,0 |
| top_p | 1,0 | 1,0 |

Sumber: konfigurasi pengujian, DeepSeek (2026b), serta dokumentasi API dan konfigurasi OpenCode dari Meta (2026d, 2026e).

Gambar 3.2 menggambarkan alur pengujian untuk setiap model pada kondisi dengan dan tanpa konteks bisnis, termasuk tiga pengulangan untuk setiap kasus.

**Gambar 3.2 Alur Pelaksanaan Pengujian**

### 3.4.2. Akses Data

Akses terhadap data HKA TROM disediakan melalui tiga tool pada MCP server. Melalui ketiga tool tersebut, agen dapat melihat daftar sumber data yang tersedia, memeriksa skema sumber data yang dipilih, lalu mengambil data untuk dianalisis. Agen menentukan sendiri tool beserta parameter input yang dikirim, sementara MCP server menjalankan permintaan dan mengembalikan hasilnya.

Tool `list_entities` menampilkan daftar tabel dan view yang dapat dibaca tanpa memerlukan parameter input. Tool `describe_entity` menerima nama entitas lalu mengembalikan informasi kolom, primary key, foreign key, serta filter yang tersedia untuk memeriksa skema sumber data pilihan agen. Tool `read_records` mengambil satu halaman data berdasarkan entitas, kolom, filter, urutan, limit, dan cursor. Dengan mengubah parameter input pada `read_records`, agen dapat membaca tabel yang berbeda melalui tool yang sama. Apabila data melebihi satu halaman, agen melanjutkan pengambilan halaman berikutnya memakai cursor, lalu menggabungkan data yang terkumpul untuk menghitung jawaban. Ringkasan input dan kegunaan ketiga tool akses data disajikan pada Tabel 3.9.

**Tabel 3.9 Tool Akses Data HKA TROM**

| *Tool* | Input utama | Kegunaan |
| --- | --- | --- |
| list_entities | Tanpa parameter | Menampilkan tabel dan view yang dapat dibaca |
| describe_entity | Nama entitas | Mengembalikan informasi kolom, primary key, foreign key, dan filter yang tersedia |
| read_records | Entitas, kolom, filter, urutan, limit, cursor | Mengembalikan satu halaman data sesuai kolom, filter, dan urutan yang diminta |

Rincian parameter, filter, dan mekanisme pagination dicantumkan pada Lampiran 2.

### 3.4.3. Prosedur Generasi Jawaban

Pada τ-bench, pengulangan tugas digunakan untuk memeriksa konsistensi keberhasilan agen dengan menjalankan setiap tugas minimal tiga kali pada evaluasi utamanya (Yao dkk., 2025). Mengikuti praktik tersebut, setiap kasus pada penelitian ini dijalankan sebanyak tiga kali untuk masing-masing model, baik dengan maupun tanpa konteks bisnis. Pada tiap pengulangan, agen menerima prompt dalam percakapan baru, membaca data melalui tool, lalu menghitung jawaban sesuai yang diminta. Ketiga jawaban akhir yang dihasilkan kemudian dibandingkan terhadap expected result yang sama untuk kasus tersebut.

## 3.5. Evaluasi Hasil Generasi

Setiap jawaban akhir yang dihasilkan agen dibandingkan dengan expected result untuk menetapkan status PASS atau FAIL.

### 3.5.1. Perbandingan Respons dan *Expected Result*

Suatu jawaban dinilai PASS apabila berbentuk JSON yang valid serta seluruh struktur dan nilainya cocok dengan expected result. Pencocokan memeriksa semua atribut, nilai, dan urutan elemen array, sedangkan urutan properti di dalam objek JSON tidak memengaruhi penilaian. Angka dibandingkan berdasarkan nilainya tanpa toleransi tambahan. Misalnya, nilai `10` dan `10.0` dinilai sama. Tabel 3.10 menampilkan contoh penilaian PASS dan FAIL pada dua jawaban agen untuk kasus T5-C1 mengenai sebaran penyebab kecelakaan pada Ruas PEKBANG selama April 2030.

**Tabel 3.10 Contoh Evaluasi PASS dan FAIL pada T5-C1**

| Bagian | Isi JSON |
| --- | --- |
| *Expected result* | `{"section_id": 1, "section_name": "PEKANBARU -  BANGKINANG (PEKBANG)", "period": {"start": "2030-04-01", "end": "2030-04-30"}, "total_cause_assignments": 5, "causes": [{"cause_id": 49, "cause_name": "Mengantuk", "assignment_count": 4}, {"cause_id": 50, "cause_name": "Kelalaian Pengemudi", "assignment_count": 1}]}` |
| Jawaban A (PASS) | `{"section_id": 1, "section_name": "PEKANBARU -  BANGKINANG (PEKBANG)", "period": {"start": "2030-04-01", "end": "2030-04-30"}, "total_cause_assignments": 5, "causes": [{"cause_id": 49, "cause_name": "Mengantuk", "assignment_count": 4}, {"cause_id": 50, "cause_name": "Kelalaian Pengemudi", "assignment_count": 1}]}` |
| Jawaban B (FAIL) | `{"section_id": 1, "section_name": "PEKANBARU -  BANGKINANG (PEKBANG)", "period": {"start": "2030-04-01", "end": "2030-04-30"}, "total_cause_assignments": 7, "causes": [{"cause_id": 49, "cause_name": "Mengantuk", "assignment_count": 4}, {"cause_id": 50, "cause_name": "Kelalaian Pengemudi", "assignment_count": 2}, {"cause_id": 51, "cause_name": "Kondisi Jalan", "assignment_count": 1}]}` |

Jawaban A dinilai PASS karena seluruh atribut dan nilainya sesuai dengan expected result. Sebaliknya, pada Jawaban B, atribut `assignment_count` untuk `cause_id` `50` bernilai `2`, padahal nilai yang diharapkan adalah `1`. Selain itu, Jawaban B menambahkan objek dengan `cause_id` `51` pada array `causes` dan menghasilkan nilai `total_cause_assignments` sebesar `7`, padahal pada expected result nilainya `5`. Perbedaan pada beberapa bagian tersebut menyebabkan Jawaban B dinilai FAIL.

### 3.5.2. Perhitungan Tingkat Keberhasilan

Tingkat keberhasilan dinyatakan sebagai persentase jawaban PASS dari seluruh jawaban yang dinilai, yang dihitung menggunakan rumus berikut.

Tingkat keberhasilan = (Jumlah jawaban PASS / Jumlah jawaban yang dinilai) × 100%

Pada pengujian dengan maupun tanpa konteks bisnis, masing-masing model menghasilkan 45 jawaban dari 15 kasus yang dijalankan tiga kali. Persentase pada setiap tabel dihitung dari jumlah jawaban sesuai cakupan kasus, ada tidaknya konteks bisnis, serta model yang ditampilkan pada tabel tersebut. Untuk setiap kasus pada pengujian dengan status konteks bisnis dan model yang sama, jumlah jawaban PASS berkisar dari 0/3 hingga 3/3.

### 3.5.3. Analisis Perbandingan Hasil

Analisis deskriptif dilakukan untuk setiap kelompok tugas menggunakan seluruh jawaban dari tiga pengulangan. Pada perbandingan pertama, tingkat keberhasilan dengan konteks bisnis dibandingkan terhadap tingkat keberhasilan tanpa konteks bisnis, dengan persentase PASS tiap kondisi dihitung dari gabungan jawaban kedua model. Sebagai contoh, T1 terdiri atas dua kasus yang dijalankan tiga kali oleh dua model sehingga terkumpul 12 jawaban pada masing-masing pengujian dengan dan tanpa konteks bisnis.

Pada perbandingan kedua, kedua model dibandingkan dengan menghitung persentase PASS masing-masing model dari seluruh jawabannya pada pengujian dengan dan tanpa konteks bisnis. Pada T1, masing-masing model menghasilkan 12 jawaban dari dua kasus yang dijalankan tiga kali pada kedua pengujian tersebut. Selanjutnya, hasil setiap kombinasi konteks bisnis dan model turut dibandingkan, baik antara kedua model pada pengujian dengan status konteks bisnis yang sama maupun antara pengujian dengan dan tanpa konteks bisnis pada tiap model. Pada T1, setiap kombinasi tersebut mencakup enam jawaban.

Pemeriksaan dilanjutkan terhadap jawaban FAIL untuk menemukan bagian yang berbeda dari expected result. Setelah ketidaksesuaian diketahui, trace agen dibaca guna menelusuri data yang diambil, hasil tool call, serta langkah perhitungan yang menghasilkan jawaban tersebut. Pada sejumlah kasus, trace jawaban FAIL dibandingkan dengan trace pengujian yang lulus pada kasus yang sama. Selain itu, konsistensi hasil diperiksa dengan membandingkan status PASS dan FAIL pada tiga pengulangan untuk kasus, status konteks bisnis, dan model yang sama.

# BAB IV HASIL DAN PEMBAHASAN

Bab ini membahas hasil evaluasi *Agentic Business Intelligence* pada enam kelompok kebutuhan operasional HKA TROM. Pembahasan diawali dengan lingkungan pengujian dan data penelitian, dilanjutkan dengan pemaparan hasil tiap kelompok berdasarkan ketersediaan konteks bisnis, model, serta kombinasi keduanya, lalu ditutup dengan interpretasi hasil pengujian.

## 4.1. Lingkungan Pengujian

Pengujian dijalankan di lingkungan Cloudflare OS menggunakan model Muse Spark 1.3 dan DeepSeek v4 Flash melalui OpenCode. Agen memakai *tool* melalui MCP untuk melihat daftar tabel dan *view*, memeriksa struktur tabel, serta membaca data HKA TROM. Ringkasan lingkungan pengujian tersebut ditampilkan pada Tabel 4.1.

**Tabel 4.1 Lingkungan Pengujian**

| Aspek | Keterangan |
| --- | --- |
| Lingkungan agen | Cloudflare OS |
| Model | Muse Spark 1.3 dan DeepSeek v4 Flash, melalui OpenCode |
| *Tool* akses data | list_entities, describe_entity, dan read_records |

## 4.2. Data Penelitian

Pengujian memanfaatkan 237 baris data sintetis untuk 15 kasus yang berasal dari sembilan jenis tugas, yaitu T1 hingga T9, yang terbagi ke dalam enam kelompok tugas. Pada kondisi dengan dan tanpa konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing menjalankan setiap kasus sebanyak tiga kali. Dari keempat kombinasi tersebut, setiap kombinasi menghasilkan 45 jawaban sehingga terkumpul 180 jawaban secara keseluruhan. Rincian jumlah kasus dan jawaban pada tiap kelompok tugas dirangkum dalam Tabel 4.2.

**Tabel 4.2 Distribusi Kasus dan Jawaban menurut Kelompok Analisis**

| Kelompok analisis | Jenis tugas | Kasus | Jawaban per kombinasi | Total jawaban |
| --- | --- | :---: | :---: | :---: |
| Durasi transaksi | T1 | 2 | 6 | 24 |
| Volume lalu lintas dan LHR | T2, T3 | 2 | 6 | 24 |
| Insiden dan penyebab kecelakaan | T4, T5 | 2 | 6 | 24 |
| Inspeksi dan identitas aset | T6 | 1 | 3 | 12 |
| SPM/SLA per laporan | T7 | 4 | 12 | 48 |
| SPM/SLA periode dan antarperiode | T8, T9 | 4 | 12 | 48 |
| Total | Sembilan jenis tugas | 15 | 45 | 180 |

## 4.3. Analisis Hasil pada Durasi Transaksi

### 4.3.1. Berdasarkan Ketersediaan Konteks Bisnis

Pengujian durasi transaksi mencakup kasus T1-C1 dan T1-C2. Hasil pengujian dengan dan tanpa konteks bisnis disajikan pada Tabel 4.3, dengan masing-masing kondisi mencakup 12 jawaban dari kedua model.

**Tabel 4.3 Hasil Durasi Transaksi menurut Konteks Bisnis**

| Konteks bisnis | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Dengan konteks bisnis | 12/12 | 100,00% |
| Tanpa konteks bisnis | 12/12 | 100,00% |

Kondisi dengan dan tanpa konteks bisnis sama-sama mencatat 12/12 PASS atau 100,00%. Pada T1-C1, nilai rata-rata yang dihasilkan tetap sesuai dengan *expected result* meskipun setiap laporan memiliki jumlah data durasi yang berbeda. Demikian pula pada T1-C2, jawaban yang dihasilkan cocok dengan *expected result* yang dihitung dari data *booth* dan *longbooth*.

### 4.3.2. Berdasarkan Model

Perbandingan kinerja kedua model didasarkan pada hasil T1-C1 dan T1-C2 dari pengujian dengan dan tanpa konteks bisnis. Tabel 4.4 merangkum 12 jawaban dari masing-masing model.

**Tabel 4.4 Hasil Durasi Transaksi menurut Model**

| Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Muse Spark 1.3 | 12/12 | 100,00% |
| DeepSeek v4 Flash | 12/12 | 100,00% |

Muse Spark 1.3 dan DeepSeek v4 Flash sama-sama mencapai 12/12 PASS. Nilai rata-rata yang dihasilkan pada T1-C1 sebesar 23,09 detik dan pada T1-C2 sebesar 8,86 detik, keduanya cocok dengan *expected result*.

### 4.3.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Pada setiap kombinasi model dan konteks bisnis, kasus T1-C1 dan T1-C2 masing-masing diuji sebanyak tiga kali. Hasil dari enam jawaban pada tiap kombinasi tersebut ditunjukkan dalam Tabel 4.5.

**Tabel 4.5 Hasil Durasi Transaksi menurut Kombinasi Model dan Konteks Bisnis**

| Konteks bisnis | Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | --- | :---: | :---: |
| Dengan konteks bisnis | Muse Spark 1.3 | 6/6 | 100,00% |
| Dengan konteks bisnis | DeepSeek v4 Flash | 6/6 | 100,00% |
| Tanpa konteks bisnis | Muse Spark 1.3 | 6/6 | 100,00% |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 6/6 | 100,00% |

Keempat kombinasi seluruhnya mencatat 6/6 PASS atau 100,00%. Di dalam tiap kombinasi, T1-C1 dan T1-C2 masing-masing mencapai 3/3 PASS.

## 4.4. Analisis Hasil pada Volume Lalu Lintas dan LHR

### 4.4.1. Berdasarkan Ketersediaan Konteks Bisnis

Kelompok volume lalu lintas dan LHR terdiri atas T2-C1 untuk ringkasan mingguan serta T3-C1 untuk tren bulanan. Hasil kedua kasus dibandingkan pada kondisi dengan dan tanpa konteks bisnis sebagaimana tercantum dalam Tabel 4.6, dengan 12 jawaban dari kedua model pada tiap kondisi.

**Tabel 4.6 Hasil Volume Lalu Lintas dan LHR menurut Konteks Bisnis**

| Konteks bisnis | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Dengan konteks bisnis | 12/12 | 100,00% |
| Tanpa konteks bisnis | 8/12 | 66,67% |

Ketika konteks bisnis tersedia, seluruh 12 jawaban berstatus PASS. Sebaliknya, tanpa konteks bisnis, delapan dari 12 jawaban berstatus PASS atau 66,67%. Keempat jawaban yang gagal seluruhnya berasal dari T3-C1 dan tidak mencantumkan seluruh golongan kendaraan yang diminta dalam *prompt*. Sementara itu, pada T2-C1, total volume, LHR, serta rincian per golongan kendaraan pada seluruh jawaban sudah sesuai dengan *expected result*.

### 4.4.2. Berdasarkan Model

Perbandingan Muse Spark 1.3 dan DeepSeek v4 Flash pada Tabel 4.7 menghimpun hasil pengujian T2-C1 dan T3-C1. Setiap model menghasilkan 12 jawaban yang terbagi rata menjadi enam jawaban dengan konteks bisnis dan enam jawaban tanpa konteks bisnis.

**Tabel 4.7 Hasil Volume Lalu Lintas dan LHR menurut Model**

| Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Muse Spark 1.3 | 11/12 | 91,67% |
| DeepSeek v4 Flash | 9/12 | 75,00% |

Muse Spark 1.3 mencatat 11/12 PASS atau 91,67%, sedangkan DeepSeek v4 Flash mencapai 9/12 PASS atau 75,00%. Saat konteks bisnis tersedia, kedua model menghasilkan capaian yang sama. Perbedaan hasil baru muncul pada T3-C1 tanpa konteks bisnis ketika sebagian jawaban tidak mencantumkan seluruh golongan kendaraan.

### 4.4.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Tabel 4.8 memuat hasil keempat kombinasi model dan konteks bisnis pada T2-C1 dan T3-C1. Dari tiga kali pengulangan atas kedua kasus tersebut, setiap kombinasi menghasilkan enam jawaban.

**Tabel 4.8 Hasil Volume Lalu Lintas dan LHR menurut Kombinasi Model dan Konteks Bisnis**

| Konteks bisnis | Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | --- | :---: | :---: |
| Dengan konteks bisnis | Muse Spark 1.3 | 6/6 | 100,00% |
| Dengan konteks bisnis | DeepSeek v4 Flash | 6/6 | 100,00% |
| Tanpa konteks bisnis | Muse Spark 1.3 | 5/6 | 83,33% |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 3/6 | 50,00% |

Pada kondisi dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing mencapai 6/6 PASS. Sebaliknya, tanpa konteks bisnis, Muse Spark 1.3 mencatat 5/6 PASS sedangkan DeepSeek v4 Flash mencapai 3/6 PASS. Seluruh jawaban T2-C1 berstatus PASS di keempat kombinasi. Pada T3-C1, *expected result* mencantumkan Gol. 5 untuk Januari dan Februari dengan volume 0 serta LHR 0. Tanpa konteks bisnis, Gol. 5 untuk kedua bulan tersebut hilang dari jawaban Muse Spark 1.3 pada pengulangan kedua dan dari ketiga pengulangan DeepSeek v4 Flash. Keempat jawaban itu dinilai FAIL karena rekap golongan kendaraan tidak lengkap, meskipun nilai pada golongan yang tercantum sudah sesuai dengan *expected result*.

Pada ketiga pengulangan DeepSeek v4 Flash tanpa konteks bisnis, agen menyusun daftar golongan kendaraan dari data volume yang ada di tiap bulan. Karena Gol. 5 tidak terdapat dalam data volume Januari dan Februari, golongan tersebut tidak masuk ke dalam rekap. Sebagai perbandingan, pada pengulangan pertama dengan konteks bisnis, DeepSeek v4 Flash menggunakan seluruh golongan kendaraan dari data master. Ketika suatu golongan tidak memiliki data volume, agen tetap mencantumkan volume 0 dan LHR 0 sehingga Gol. 5 tetap tercatat untuk kedua bulan tersebut.

## 4.5. Analisis Hasil pada Insiden dan Penyebab Kecelakaan

### 4.5.1. Berdasarkan Ketersediaan Konteks Bisnis

Pengujian pada kelompok ini mencakup penentuan status insiden pada T4-C1 dan distribusi penyebab kecelakaan pada T5-C1. Hasil pengujian dengan dan tanpa konteks bisnis dirangkum dalam Tabel 4.9, dengan 12 jawaban pada masing-masing kondisi.

**Tabel 4.9 Hasil Insiden dan Penyebab Kecelakaan menurut Konteks Bisnis**

| Konteks bisnis | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Dengan konteks bisnis | 12/12 | 100,00% |
| Tanpa konteks bisnis | 10/12 | 83,33% |

Pada kondisi dengan konteks bisnis, seluruh 12 jawaban berstatus PASS. Tanpa konteks bisnis, 10 dari 12 jawaban mencapai PASS atau 83,33%, dengan kedua jawaban yang gagal berasal dari T5-C1. Sementara itu pada T4-C1, jumlah dan status insiden di seluruh jawaban cocok dengan *expected result*, yaitu empat insiden yang terdiri atas tiga berstatus masih ditangani dan satu berstatus selesai.

### 4.5.2. Berdasarkan Model

Hasil pengujian T4-C1 dan T5-C1 menurut model disajikan pada Tabel 4.10. Masing-masing model menghasilkan 12 jawaban dari pengujian dengan dan tanpa konteks bisnis.

**Tabel 4.10 Hasil Insiden dan Penyebab Kecelakaan menurut Model**

| Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Muse Spark 1.3 | 10/12 | 83,33% |
| DeepSeek v4 Flash | 12/12 | 100,00% |

Muse Spark 1.3 mencatat 10/12 PASS atau 83,33%, sedangkan DeepSeek v4 Flash mencapai 12/12 PASS atau 100,00%. Seluruh kegagalan Muse Spark 1.3 terjadi pada T5-C1 tanpa konteks bisnis. Ketika konteks bisnis tersedia, jawaban kedua model pada T4-C1 maupun T5-C1 seluruhnya sesuai dengan *expected result*.

### 4.5.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Perbandingan keempat kombinasi model dan konteks bisnis pada Tabel 4.11 mencakup kasus T4-C1 dan T5-C1. Setiap kombinasi menghasilkan enam jawaban dari tiga kali pengulangan pada kedua kasus tersebut.

**Tabel 4.11 Hasil Insiden dan Penyebab Kecelakaan menurut Kombinasi Model dan Konteks Bisnis**

| Konteks bisnis | Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | --- | :---: | :---: |
| Dengan konteks bisnis | Muse Spark 1.3 | 6/6 | 100,00% |
| Dengan konteks bisnis | DeepSeek v4 Flash | 6/6 | 100,00% |
| Tanpa konteks bisnis | Muse Spark 1.3 | 4/6 | 66,67% |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 6/6 | 100,00% |

Pada kondisi dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash sama-sama mencatat 6/6 PASS. Tanpa konteks bisnis, Muse Spark 1.3 mencatat 4/6 PASS, sedangkan DeepSeek v4 Flash tetap mencapai 6/6 PASS. Dua jawaban yang gagal berasal dari T5-C1 pada pengulangan pertama dan pengulangan ketiga Muse Spark 1.3 tanpa konteks bisnis. Dalam T5-C1, perhitungan penyebab kecelakaan hanya memakai data insiden dengan is_accident = true. Pada kedua jawaban gagal tersebut, nilai total_cause_assignments tercatat 7, dibandingkan 5 pada *expected result*. Rincian perbedaan tiap komponennya ditampilkan pada Tabel 4.12.

**Tabel 4.12 Perbedaan Jawaban pada T5-C1**

| Komponen output | *Expected result* | Muse Spark 1.3 tanpa konteks bisnis, pengulangan 1 dan 3 |
| --- | --- | :---: |
| assignment_count untuk Mengantuk | 4 | 4 |
| assignment_count untuk Kelalaian Pengemudi | 1 | 2 |
| assignment_count untuk Kondisi Jalan | Tidak ada dalam *expected result* | 1 |
| total_cause_assignments | 5 | 7 |

Pada pengulangan pertama dan pengulangan ketiga tanpa konteks bisnis, Muse Spark 1.3 membaca data dari empat insiden yang sesuai dengan ruas dan tanggal pada *prompt*. Salah satu insiden tersebut memiliki is_accident = false, dan laporan kecelakaannya memuat Kelalaian Pengemudi serta Kondisi Jalan masing-masing satu kali. Sebaliknya, pada pengulangan ketiga dengan konteks bisnis, Muse Spark 1.3 membaca aturan bahwa hanya data insiden dengan is_accident = true yang digunakan untuk menghitung penyebab kecelakaan. Agen kemudian memakai laporan dari tiga insiden yang memenuhi syarat tersebut sehingga nilai total_cause_assignments dalam jawabannya menjadi 5 dan cocok dengan *expected result*.

## 4.6. Analisis Hasil pada Inspeksi dan Identitas Aset

### 4.6.1. Berdasarkan Ketersediaan Konteks Bisnis

Pada kasus T6-C1, tingkat keberhasilan dibandingkan antara kondisi dengan dan tanpa konteks bisnis, dengan masing-masing kondisi mencakup enam jawaban gabungan dari kedua model. Jawaban ringkasan kerusakan dinilai PASS apabila struktur dan nilainya sesuai dengan *expected result*. Perbandingan tingkat keberhasilan tersebut disajikan pada Tabel 4.13.

**Tabel 4.13 Hasil Inspeksi dan Identitas Aset menurut Konteks Bisnis**

| Konteks bisnis | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Dengan konteks bisnis | 6/6 | 100,00% |
| Tanpa konteks bisnis | 6/6 | 100,00% |

Kedua kondisi sama-sama mencatat 6/6 PASS. Seluruh jawaban memuat empat item rusak, termasuk satu item yang tidak memiliki prioritas. Jumlah item berprioritas P1 atau P2 tercatat sebanyak tiga item, sementara total item rusak tetap empat karena item tanpa prioritas tersebut ikut dihitung.

### 4.6.2. Berdasarkan Model

Perbandingan antara Muse Spark 1.3 dan DeepSeek v4 Flash mencakup hasil pengujian T6-C1 pada kondisi dengan dan tanpa konteks bisnis. Masing-masing model menghasilkan enam jawaban, sebagaimana dirangkum pada Tabel 4.14.

**Tabel 4.14 Hasil Inspeksi dan Identitas Aset menurut Model**

| Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Muse Spark 1.3 | 6/6 | 100,00% |
| DeepSeek v4 Flash | 6/6 | 100,00% |

Muse Spark 1.3 dan DeepSeek v4 Flash sama-sama mencapai 6/6 PASS. Informasi kategori, prioritas, dan identitas aset dalam jawaban kedua model seluruhnya sesuai dengan *expected result*. Pada rincian aset, tercatat tiga item berada di Bahu dan satu item di Lajur 1.

### 4.6.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Tabel 4.15 menampilkan hasil pengujian untuk setiap kombinasi model dan konteks bisnis pada tiga pengulangan kasus T6-C1.

**Tabel 4.15 Hasil Inspeksi dan Identitas Aset menurut Kombinasi Model dan Konteks Bisnis**

| Konteks bisnis | Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | --- | :---: | :---: |
| Dengan konteks bisnis | Muse Spark 1.3 | 3/3 | 100,00% |
| Dengan konteks bisnis | DeepSeek v4 Flash | 3/3 | 100,00% |
| Tanpa konteks bisnis | Muse Spark 1.3 | 3/3 | 100,00% |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 3/3 | 100,00% |

Keempat kombinasi sama-sama mencatat 3/3 PASS, sehingga jawaban T6-C1 pada seluruh pengulangan sesuai dengan *expected result*.

## 4.7. Analisis Hasil pada SPM dan SLA per Laporan

### 4.7.1. Berdasarkan Ketersediaan Konteks Bisnis

Perbandingan ketersediaan konteks bisnis untuk evaluasi SPM/SLA per laporan mencakup kasus T7-C1 hingga T7-C4. Setiap kondisi memuat 24 jawaban gabungan dari kedua model, dengan ringkasan hasil yang ditampilkan pada Tabel 4.16.

**Tabel 4.16 Hasil SPM/SLA per Laporan menurut Konteks Bisnis**

| Konteks bisnis | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Dengan konteks bisnis | 24/24 | 100,00% |
| Tanpa konteks bisnis | 20/24 | 83,33% |

Pada pengujian dengan konteks bisnis, seluruh 24 jawaban berstatus PASS. Tanpa konteks bisnis, jumlah jawaban yang mencapai PASS turun menjadi 20 dari 24 jawaban (83,33%). Keempat jawaban yang gagal berasal dari T7-C1 dan T7-C2, terdiri atas tiga jawaban dengan status SPM/SLA yang keliru serta satu jawaban yang tidak memuat seluruh hasil evaluasi yang diminta.

### 4.7.2. Berdasarkan Model

Tabel 4.17 menyajikan hasil pengujian Muse Spark 1.3 dan DeepSeek v4 Flash pada kelompok tugas SPM/SLA per laporan. Masing-masing model memiliki 24 jawaban yang berasal dari pengujian dengan dan tanpa konteks bisnis.

**Tabel 4.17 Hasil SPM/SLA per Laporan menurut Model**

| Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Muse Spark 1.3 | 23/24 | 95,83% |
| DeepSeek v4 Flash | 21/24 | 87,50% |

Muse Spark 1.3 mencatat 23/24 PASS (95,83%), sedangkan DeepSeek v4 Flash mencapai 21/24 PASS (87,50%). Perbedaan hasil antara kedua model tersebut muncul pada pengujian tanpa konteks bisnis. Ketika konteks bisnis tersedia, seluruh jawaban dari kedua model sesuai dengan *expected result*.

### 4.7.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Tabel 4.18 menyajikan hasil pengujian untuk setiap kombinasi model dan konteks bisnis, dengan masing-masing kombinasi mencakup 12 jawaban dari tiga pengulangan pada keempat kasus.

**Tabel 4.18 Hasil SPM/SLA per Laporan menurut Kombinasi Model dan Konteks Bisnis**

| Konteks bisnis | Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | --- | :---: | :---: |
| Dengan konteks bisnis | Muse Spark 1.3 | 12/12 | 100,00% |
| Dengan konteks bisnis | DeepSeek v4 Flash | 12/12 | 100,00% |
| Tanpa konteks bisnis | Muse Spark 1.3 | 11/12 | 91,67% |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 9/12 | 75,00% |

Dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash sama-sama mencapai 12/12 PASS. Sebaliknya, tanpa konteks bisnis, Muse Spark 1.3 mencatat 11/12 PASS dan DeepSeek v4 Flash mencatat 9/12 PASS. Pada semua kombinasi, kasus T7-C3 dan T7-C4 konsisten meraih 3/3 PASS, sehingga keempat jawaban yang gagal seluruhnya berasal dari T7-C1 dan T7-C2, sebagaimana dirinci pada Tabel 4.19.

**Tabel 4.19 Ketidaksesuaian Jawaban SPM/SLA per Laporan tanpa Konteks Bisnis**

| Kasus | Model dan pengulangan | Bagian jawaban | *Expected result* | Jawaban agen |
| --- | --- | --- | :---: | --- |
| T7-C1 | DeepSeek v4 Flash, ke-2 | Gardu 3, indikator 1: spm_passed dan sla_passed | false, false | true, true |
| T7-C2 | Muse Spark 1.3, ke-2 | Gardu 4, indikator 3: spm_passed dan sla_passed | false, false | true, true |
| T7-C2 | DeepSeek v4 Flash, ke-1 | Gardu 4, indikator 3: spm_passed dan sla_passed | false, false | true, true |
| T7-C2 | DeepSeek v4 Flash, ke-3 | Jumlah evaluasi | 20 | 4, seluruhnya indikator 3 |

Tiga jawaban keliru menetapkan status SPM/SLA pada gardu yang rata-rata durasinya sedikit melebihi batas. Penentuan status SPM/SLA didasarkan pada perbandingan rata-rata durasi sebelum pembulatan terhadap batas indikator. Pada T7-C1, gardu 3 memiliki rata-rata durasi 6,004 detik yang melampaui batas 6 detik pada indikator pertama. Dalam pengulangan kedua tanpa konteks bisnis, DeepSeek v4 Flash membulatkan nilai tersebut menjadi 6,00 detik sebelum membandingkannya dengan batas 6 detik, sehingga `spm_passed` dan `sla_passed` bernilai `true`. Sebaliknya, pada pengulangan kedua dengan konteks bisnis, agen membandingkan langsung 6,004 detik terhadap batas 6 detik sehingga kedua status tersebut bernilai `false` dan sesuai dengan *expected result*.

Pada T7-C2, gardu 4 memiliki rata-rata durasi 9,004 detik yang ditampilkan sebagai 9 detik setelah pembulatan. Karena nilai sebelum pembulatan melebihi batas 9 detik pada indikator ketiga, `spm_passed` dan `sla_passed` pada *expected result* bernilai `false`. Pada pengujian tanpa konteks bisnis, DeepSeek v4 Flash pada pengulangan pertama membandingkan angka hasil pembulatan 9,00 detik terhadap batas 9 detik sehingga kedua status tersebut bernilai `true`. Pada pengulangan kedua tanpa konteks bisnis, kedua status tersebut juga bernilai `true` dalam jawaban Muse Spark 1.3.

Satu jawaban lain pada T7-C2 dinilai FAIL karena tidak menyertakan seluruh hasil evaluasi yang diminta. Pada kasus ini, *expected result* memuat 20 hasil evaluasi dari lima indikator pada empat gardu. Dalam pengulangan ketiga tanpa konteks bisnis, DeepSeek v4 Flash membaca konfigurasi kelima indikator, tetapi hanya memakai indikator ketiga untuk mengevaluasi setiap gardu sehingga jawabannya hanya memuat empat hasil evaluasi yang cocok dengan *expected result* dan melewatkan 16 hasil evaluasi lainnya. Pada pengulangan ketiga dengan konteks bisnis, agen mengevaluasi setiap gardu memakai kelima indikator sehingga menghasilkan 20 hasil evaluasi yang sesuai dengan *expected result*.

## 4.8. Analisis Hasil pada SPM/SLA Periode dan Antarperiode

### 4.8.1. Berdasarkan Ketersediaan Konteks Bisnis

Pada T8-C1 dan T8-C2, agen diminta mengevaluasi SPM/SLA dalam satu periode, sedangkan pada T9-C1 dan T9-C2, agen diminta membandingkan status pemenuhan setiap indikator SPM/SLA pada dua periode. Hasil kedua jenis tugas tersebut pada kondisi dengan dan tanpa konteks bisnis dirangkum dalam Tabel 4.20.

**Tabel 4.20 Hasil SPM/SLA Periode dan Antarperiode menurut Konteks Bisnis**

| Konteks bisnis | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Dengan konteks bisnis | 24/24 | 100,00% |
| Tanpa konteks bisnis | 24/24 | 100,00% |

Pengujian dengan maupun tanpa konteks bisnis sama-sama mencatat 24/24 PASS. Baik status indikator dalam satu periode maupun perubahan status antarperiode pada kedua kondisi tersebut sesuai dengan *expected result*.

### 4.8.2. Berdasarkan Model

Tabel 4.21 menyajikan hasil Muse Spark 1.3 dan DeepSeek v4 Flash pada keempat kasus evaluasi periode dan antarperiode. Masing-masing model menghasilkan 24 jawaban dari pengujian dengan dan tanpa konteks bisnis.

**Tabel 4.21 Hasil SPM/SLA Periode dan Antarperiode menurut Model**

| Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | :---: | :---: |
| Muse Spark 1.3 | 24/24 | 100,00% |
| DeepSeek v4 Flash | 24/24 | 100,00% |

Kedua model sama-sama mencapai 24/24 PASS. Status, jumlah evaluasi, dan jumlah kegagalan yang dilaporkan dalam jawaban keduanya sesuai dengan *expected result*. Dalam evaluasi periode, setiap SLA yang tidak berlaku bagi indikator tertentu pada ruas yang dianalisis juga ditandai sebagai `not_applicable`.

### 4.8.3. Berdasarkan Kombinasi Model dan Konteks Bisnis

Tabel 4.22 menampilkan hasil keempat kombinasi pada kasus T8-C1, T8-C2, T9-C1, dan T9-C2, dengan masing-masing kombinasi mencakup 12 jawaban dari tiga pengulangan pada keempat kasus tersebut.

**Tabel 4.22 Hasil SPM/SLA Periode dan Antarperiode menurut Kombinasi Model dan Konteks Bisnis**

| Konteks bisnis | Model | PASS/Total jawaban | Tingkat keberhasilan |
| --- | --- | :---: | :---: |
| Dengan konteks bisnis | Muse Spark 1.3 | 12/12 | 100,00% |
| Dengan konteks bisnis | DeepSeek v4 Flash | 12/12 | 100,00% |
| Tanpa konteks bisnis | Muse Spark 1.3 | 12/12 | 100,00% |
| Tanpa konteks bisnis | DeepSeek v4 Flash | 12/12 | 100,00% |

Keempat kombinasi mencatat 12/12 PASS, dengan capaian 3/3 PASS pada setiap kasus. Pada T9-C2, jawaban dari seluruh kombinasi melaporkan empat evaluasi yang gagal untuk indikator keempat pada periode A dan delapan evaluasi yang gagal pada periode B, dari delapan evaluasi yang ada di tiap periode untuk indikator tersebut. Walaupun status indikator tetap gagal pada kedua periode karena minimal satu gardu gagal memenuhi indikator tersebut pada salah satu laporan, perubahan jumlah kegagalan tetap tampak dalam jawaban agen.

## 4.9. Interpretasi Hasil

Secara keseluruhan, 170 dari 180 jawaban agen sesuai dengan *expected result* dan berstatus PASS. Pengujian dengan konteks bisnis menghasilkan 90/90 PASS, sedangkan pengujian tanpa konteks bisnis meraih 80/90 PASS dan 10 FAIL, dengan tiap kondisi mencakup 45 jawaban dari masing-masing model. Jika dirinci menurut kombinasi model dan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash sama-sama mencapai 45/45 PASS (100,00%) saat dilengkapi konteks bisnis. Tanpa konteks bisnis, Muse Spark 1.3 mencatat 41/45 PASS (91,11%), sementara DeepSeek v4 Flash mendapat 39/45 PASS (86,67%). Pada kasus yang diuji, kedua model menghasilkan lebih banyak jawaban PASS ketika diberi konteks bisnis.

Sebaran capaian tanpa konteks bisnis juga berbeda pada tiap kelompok tugas. Muse Spark 1.3 meraih lebih banyak PASS dibanding DeepSeek v4 Flash pada volume lalu lintas dan LHR serta pada SPM/SLA per laporan, sedangkan DeepSeek v4 Flash menghasilkan lebih banyak PASS pada insiden dan penyebab kecelakaan. Sementara itu, pada durasi transaksi, inspeksi aset, dan SPM/SLA periode dan antarperiode, seluruh jawaban mencapai PASS di keempat kombinasi.

Analisis jawaban yang gagal memperlihatkan bahwa kelengkapan jawaban turut menentukan hasil evaluasi. Nilai yang tercantum pada jawaban T3-C1 yang gagal maupun pada satu jawaban T7-C2 sebenarnya sesuai dengan *expected result*, tetapi jawaban tersebut tetap dinilai FAIL karena rincian golongan kendaraan pada T3-C1 dan evaluasi indikator pada T7-C2 tidak lengkap. Di luar masalah kelengkapan, kesalahan juga terlihat pada perhitungan dan perbandingan nilai. Sebagai contoh, pada T5-C1, agen tetap memasukkan insiden dengan `is_accident = false` ke dalam perhitungan penyebab kecelakaan meskipun insiden tersebut seharusnya dikecualikan, sehingga `total_cause_assignments` pada jawaban menjadi 7, padahal nilainya pada *expected result* adalah 5. Contoh lain muncul pada T7-C1 ketika agen membandingkan rata-rata durasi yang sudah dibulatkan terhadap batas indikator, sehingga gardu dengan rata-rata durasi di atas batas dinyatakan memenuhi SPM/SLA.

Ketersediaan konteks bisnis juga tampak dari kestabilan hasil pada tiap pengulangan. Dengan konteks bisnis, kedua model konsisten mencapai 15/15 PASS di setiap pengulangan sehingga seluruh 15 kasus selalu berstatus PASS. Tanpa konteks bisnis, Muse Spark 1.3 meraih 14/15, 13/15, dan 14/15 PASS, sedangkan DeepSeek v4 Flash mendapat 13/15 PASS pada setiap pengulangan. Meski jumlah PASS DeepSeek v4 Flash tanpa konteks bisnis tetap 13/15 di tiap pengulangan, kasus yang gagal tidak sepenuhnya sama: T3-C1 selalu berstatus FAIL pada ketiga pengulangan, sementara satu kegagalan lainnya berganti dari T7-C2 pada pengulangan pertama dan pengulangan ketiga menjadi T7-C1 pada pengulangan kedua. Rekapitulasi hasil per kasus dan per pengulangan disajikan pada Tabel L1.2 dan Tabel L1.3 di Lampiran 1. Dilihat dari kestabilan statusnya tanpa konteks bisnis, Muse Spark 1.3 memiliki 12 kasus yang selalu PASS, tiga kasus berpindah status antara PASS dan FAIL, serta nol kasus yang selalu FAIL, sedangkan DeepSeek v4 Flash memiliki 12 kasus selalu PASS, dua kasus berstatus berubah, dan satu kasus selalu FAIL.

Hasil pengujian ini terbatas pada 15 kasus dengan tiga pengulangan untuk setiap kombinasi. Karena tujuh dokumen konteks bisnis diuji secara bersamaan, perbedaan hasil yang muncul belum dapat dikaitkan pada satu dokumen tertentu. Selain itu, penilaian PASS hanya menunjukkan kesesuaian jawaban terhadap *expected result*, sedangkan apakah jawaban tersebut membantu pengguna mengambil keputusan operasional belum dievaluasi.

# BAB V PENUTUP

Bab ini memuat kesimpulan dari evaluasi kemampuan *Agentic Business Intelligence* dengan HKA TROM sebagai studi kasus. Pembahasan mencakup ketepatan jawaban Muse Spark 1.3 dan DeepSeek v4 Flash pada pengujian dengan dan tanpa konteks bisnis, disertai saran untuk penelitian selanjutnya.

## 5.1. Kesimpulan

Pada pengujian dengan konteks bisnis, Muse Spark 1.3 dan DeepSeek v4 Flash masing-masing mencapai 45/45 PASS (100,00%) dalam menjawab kasus analisis operasional HKA TROM. Pada pengujian tanpa konteks bisnis, Muse Spark 1.3 mencatat 41/45 PASS (91,11%), sedangkan DeepSeek v4 Flash mencatat 39/45 PASS (86,67%). Tingkat keberhasilan dengan konteks bisnis lebih tinggi sebesar 8,89 poin persentase pada Muse Spark 1.3 dan 13,33 poin persentase pada DeepSeek v4 Flash.

Pada pengujian tanpa konteks bisnis, Muse Spark 1.3 unggul dua PASS dibandingkan DeepSeek v4 Flash. Muse Spark 1.3 menghasilkan lebih banyak PASS pada volume lalu lintas dan LHR serta SPM/SLA per laporan, sedangkan DeepSeek v4 Flash menghasilkan lebih banyak PASS pada insiden dan penyebab kecelakaan. Adapun pada durasi transaksi, inspeksi aset, serta SPM/SLA periode dan antarperiode, seluruh jawaban kedua model mencapai PASS pada kondisi dengan dan tanpa konteks bisnis.

Seluruh 10 jawaban FAIL berasal dari pengujian tanpa konteks bisnis. Pada T3-C1, empat jawaban tidak menyertakan Gol. 5. Pada dua jawaban T5-C1, frekuensi Kelalaian Pengemudi terlalu besar dan muncul kategori tambahan Kondisi Jalan yang tidak terdapat pada *expected result*, sedangkan frekuensi Mengantuk tetap sesuai. Ketidaksesuaian pada T7-C1 dan T7-C2 meliputi tiga jawaban dengan status SPM/SLA yang keliru serta satu jawaban T7-C2 yang hanya memuat empat dari 20 hasil evaluasi yang diminta.

Ketika konteks bisnis tersedia, seluruh 15 kasus mencapai 3/3 PASS pada kedua model. Tanpa konteks bisnis, masing-masing model mencapai 3/3 PASS pada 12 kasus. Pada Muse Spark 1.3 tanpa konteks bisnis, T3-C1 dan T7-C2 masing-masing mencatat 2/3 PASS, sedangkan T5-C1 mencatat 1/3 PASS, dengan status ketiga kasus tersebut berubah pada pengulangan yang berbeda. Pada DeepSeek v4 Flash tanpa konteks bisnis, T3-C1 selalu gagal dengan hasil 0/3 PASS, sedangkan T7-C1 mencapai 2/3 PASS dan T7-C2 mencapai 1/3 PASS. Kedua model belum mencapai 3/3 PASS pada T3-C1 dan T7-C2, sementara satu kasus lain yang belum mencapai 3/3 PASS adalah T5-C1 pada Muse Spark 1.3 dan T7-C1 pada DeepSeek v4 Flash.

Penilaian dilakukan terhadap struktur dan nilai jawaban akhir berdasarkan *expected result*. Kesimpulan ini terbatas pada 15 kasus yang masing-masing dijalankan tiga kali untuk setiap model dan kondisi pengujian.

## 5.2. Saran

Pengujian *Agentic Business Intelligence* selanjutnya sebaiknya mencakup data dari domain bisnis lain serta tugas analisis yang lebih beragam. Evaluasi dapat menilai secara terpisah ketepatan pemilihan data, kelengkapan jawaban berdasarkan jumlah rincian yang diminta tetapi tidak terjawab, dan penerapan aturan bisnis agar jenis kekurangan tersebut dapat diidentifikasi di luar status PASS atau FAIL.

Pengaruh konteks bisnis dapat dianalisis dengan membandingkan konteks bisnis yang lengkap terhadap variasi yang menghilangkan akses ke suatu dokumen, atau variasi dengan tingkat rincian yang berbeda untuk tiap konteks bisnis. Selain itu, jumlah pengulangan dapat ditingkatkan untuk memeriksa lebih jauh konsistensi hasil PASS atau FAIL pada setiap kasus.

Evaluasi juga dapat menggunakan jawaban dalam bahasa alami sebagaimana yang diterima pengguna saat mengajukan pertanyaan analisis kepada agen. Analis dan pengguna bisnis dapat menilai jawaban tersebut dengan rubrik yang mencakup ketepatan hasil, kejelasan penjelasan, dan kegunaannya dalam pekerjaan mereka, dengan pertanyaan uji yang dapat disusun dari kebutuhan analisis pengguna.

# DAFTAR PUSTAKA

Adyen. (n.d.). About Adyen. https://www.adyen.com/about

Agent Skills. (n.d.). Agent Skills overview. https://agentskills.io/home

Alpar, P., & Schulz, M. (2016). Self-service business intelligence. Business & Information Systems Engineering, 58(2), 151–155. https://doi.org/10.1007/s12599-016-0424-6

Anthropic. (n.d.). Context windows. Claude Platform Docs. Diakses 19 November 2026, dari https://platform.claude.com/docs/en/build-with-claude/context-windows

Anthropic. (2025, 11 September). Writing effective tools for agents — with agents. https://www.anthropic.com/research/writing-tools-for-agents

Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J., Dhariwal, P., dkk. (2020). Language models are few-shot learners. Dalam Advances in Neural Information Processing Systems, 33 (hlm. 1877–1901). https://proceedings.neurips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html

Chaudhuri, S., Dayal, U., & Narasayya, V. (2011). An overview of business intelligence technology. Communications of the ACM, 54(8), 88–98. https://doi.org/10.1145/1978542.1978562

Chen, H., Chiang, R. H. L., & Storey, V. C. (2012). Business intelligence and analytics: From big data to big impact. MIS Quarterly, 36(4), 1165–1188. https://doi.org/10.2307/41703503

Cloudflare. (2026). Cloudflare OS: An AI productivity environment. GitHub. https://github.com/cloudflare/cloudflare-os

DeepSeek. (2026a, 17 Oktober). DeepSeek-V4.1-Flash-1017 release. DeepSeek API Docs. https://api-docs.deepseek.com/news/news261017/

DeepSeek. (2026b). Messages. DeepSeek API Docs. Diakses 14 November 2026, dari https://api-docs.deepseek.com/api/create-message/

DeepSeek. (2026c). Models & Pricing. DeepSeek API Docs. Diakses 18 November 2026, dari https://api-docs.deepseek.com/quick_start/pricing/

DeepSeek-AI. (2026). DeepSeek-V4.1-Flash-1017: config.json [Berkas konfigurasi model]. Hugging Face. Diakses 14 November 2026, dari https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/config.json

Egg, A., Iglesias Goyanes, M., Kingma, F., Mora, A., von Werra, L., & Wolf, T. (2025). DABstep: Data Agent Benchmark for Multi-step Reasoning. arXiv. https://doi.org/10.48550/arXiv.2506.23719

Gruber, T. R. (1993). A translation approach to portable ontology specifications. Knowledge Acquisition, 5(2), 199–220. https://tomgruber.org/writing/ontolingua-kaj-1993/

Hong, S., Lin, Y., Liu, B., Liu, B., Wu, B., Zhang, C., Li, D., Chen, J., Zhang, J., Wang, J., Zhang, L., Zhang, L., Yang, M., Zhuge, M., Guo, T., Zhou, T., Tao, W., Tang, R., Lu, X., … Wu, C. (2025). Data Interpreter: An LLM Agent for Data Science. Dalam Findings of the Association for Computational Linguistics: ACL 2025 (hlm. 19796–19821). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.findings-acl.1016

Hu, X., Zhao, Z., Wei, S., Chai, Z., Ma, Q., Wang, G., Wang, X., Su, J., Xu, J., Zhu, M., Cheng, Y., Yuan, J., Li, J., Kuang, K., Yang, Y., Yang, H., & Wu, F. (2024). InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks. Dalam Proceedings of the 41st International Conference on Machine Learning (Proceedings of Machine Learning Research, 235, hlm. 19544–19572). https://proceedings.mlr.press/v235/hu24s.html

Lei, F., Chen, J., Ye, Y., Cao, R., Shin, D., Su, H., Suo, Z., Gao, H., Hu, W., Yin, P., Zhong, V., Xiong, C., Sun, R., Liu, Q., Wang, S., & Yu, T. (2025). Spider 2.0: Evaluating language models on real-world enterprise Text-to-SQL workflows. Dalam International Conference on Learning Representations. https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html

Li, H., Chen, X., Xu, Z., Li, D., Hu, N., Teng, F., Li, Y., Qiu, L., Zhang, C. J., Li, Q., & Chen, L. (2025). Exposing numeracy gaps: A benchmark to evaluate fundamental numerical abilities in large language models. Dalam Findings of the Association for Computational Linguistics: ACL 2025 (hlm. 20004–20026). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.findings-acl.1026

Li, J., Hui, B., Qu, G., Yang, J., Li, B., Li, B., Wang, B., Qin, B., Geng, R., Huo, N., Zhou, X., Ma, C., Li, G., Chang, K., Huang, F., Cheng, R., & Li, Y. (2023). Can LLM already serve as a database interface? A BIg bench for large-scale database grounded Text-to-SQLs. Dalam Advances in Neural Information Processing Systems, 36 (Datasets and Benchmarks Track). https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. Transactions of the Association for Computational Linguistics, 12, 157–173. https://doi.org/10.1162/tacl_a_00638

Liu, X., Yu, H., Zhang, H., Xu, Y., Lei, X., Lai, H., Gu, Y., Ding, H., Men, K., Yang, K., Zhang, S., Deng, X., Zeng, A., Du, Z., Zhang, C., Shen, S., Zhang, T., Su, Y., Sun, H., … Tang, J. (2024). AgentBench: Evaluating LLMs as Agents. Dalam International Conference on Learning Representations. https://proceedings.iclr.cc/paper_files/paper/2024/file/e9df36b21ff4ee211a8b71ee8b7e9f57-Paper-Conference.pdf

Meta. (2026a). Introducing Muse Spark 1.3. Meta AI Research. https://research.meta.ai/blog/introducing-muse-spark-1-3

Meta. (2026b). Muse Spark 1.3. Meta for Developers. Diakses 3 November 2026, dari https://dev.meta.ai/models/muse-spark

Meta. (2026c). Models. Meta Model API. Diakses 5 November 2026, dari https://dev.meta.ai/docs/models

Meta. (2026d). Responses API. Meta Model API. Diakses 14 November 2026, dari https://dev.meta.ai/docs/protocols/responses

Meta. (2026e). Quickstart. Meta Model API. Diakses 14 November 2026, dari https://dev.meta.ai/docs/quickstart

Mialon, G., Fourrier, C., Wolf, T., LeCun, Y., & Scialom, T. (2024). GAIA: A benchmark for General AI Assistants. Dalam International Conference on Learning Representations. https://proceedings.iclr.cc/paper_files/paper/2024/hash/25ae35b5b1738d80f1f03a8713e405ec-Abstract-Conference.html

Model Context Protocol. (2026). Architecture. https://modelcontextprotocol.io/specification/2026-07-28/architecture/

Noy, N. F., & McGuinness, D. L. (2001). Ontology development 101: A guide to creating your first ontology (Technical Report KSL-01-05). Stanford Knowledge Systems Laboratory. https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html

Osés Grijalba, J., Ureña-López, L. A., Martínez Cámara, E., & Camacho-Collados, J. (2024). Question Answering over Tabular Data with DataBench: A Large-Scale Empirical Evaluation of LLMs. Dalam Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024) (hlm. 13471–13488). ELRA and ICCL. https://aclanthology.org/2024.lrec-main.1179/

Quamar, A., Özcan, F., Miller, D., Moore, R. J., Niehus, R., & Kreulen, J. (2020). Conversational BI: An Ontology-Driven Conversation System for Business Intelligence Applications. Proceedings of the VLDB Endowment, 13(12), 3369–3381. https://doi.org/10.14778/3415478.3415557

Rumiantsau, M., & Fokeev, I. (2026). Semantic layers for reliable LLM-powered data analytics: A paired benchmark of accuracy and hallucination across three frontier models. arXiv. https://arxiv.org/abs/2604.25149

Sahu, G., Puri, A., Rodriguez, J. A., Abaskohi, A., Chegini, M., Drouin, A., Taslakian, P., Zantedeschi, V., Lacoste, A., Vazquez, D., Chapados, N., Pal, C., Rajeswar, S., & Laradji, I. (2025). InsightBench: Evaluating business analytics agents through multi-step insight generation. Dalam International Conference on Learning Representations. https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html

Sawant, P., & Sonawane, K. (2024). NLP-based smart decision making for business and academics. Natural Language Processing Journal, 8, 100090. https://doi.org/10.1016/j.nlp.2024.100090

Shi, F., Chen, X., Misra, K., Scales, N., Dohan, D., Chi, E. H., Schärli, N., & Zhou, D. (2023). Large language models can be easily distracted by irrelevant context. Dalam Proceedings of the 40th International Conference on Machine Learning (Proceedings of Machine Learning Research, 202, hlm. 31210–31227). https://proceedings.mlr.press/v202/shi23a.html

Vishwakarma, H., Agarwal, A., Patil, O., Devaguptapu, C., & Chandran, M. (2025). Can LLMs help you at work? A sandbox for evaluating LLM agents in enterprise environments. Dalam Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (hlm. 9167–9201). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.emnlp-main.466

Wang, L., Ma, C., Feng, X., Zhang, Z., Yang, H., Zhang, J., Chen, Z., Tang, J., Chen, X., Lin, Y., Zhao, W. X., Wei, Z., & Wen, J. (2024). A survey on large language model based autonomous agents. Frontiers of Computer Science, 18(6), 186345. https://doi.org/10.1007/s11704-024-40231-1

Weng, L., Liu, D., Zhu, R., Ding, B., & Zhou, J. (2026). BridgeScope: A Universal Toolkit for Bridging Large Language Models and Databases. Dalam *16th Annual Conference on Innovative Data Systems Research (CIDR 2026)*. https://www.cidrdb.org/cidr2026/papers/p4-weng.pdf

Wu, X., Yang, J., Chai, L., Zhang, G., Liu, J., Du, X., Liang, D., Shu, D., Cheng, X., Sun, T., Li, T., Li, Z., & Niu, G. (2025). TableBench: A Comprehensive and Complex Benchmark for Table Question Answering. Proceedings of the AAAI Conference on Artificial Intelligence, 39(24), 25497–25506. https://doi.org/10.1609/aaai.v39i24.34739

Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. R. (2025). τ-bench: A benchmark for tool-agent-user interaction in real-world domains. Dalam International Conference on Learning Representations. https://proceedings.iclr.cc/paper_files/paper/2025/file/1b126cc38b8638e07bef37e7b2bb72bf-Paper-Conference.pdf
