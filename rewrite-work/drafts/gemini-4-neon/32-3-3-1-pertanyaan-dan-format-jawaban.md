### 3.3.1. Pertanyaan dan Format Jawaban

Setiap kasus menggunakan satu prompt yang berisi pertanyaan analisis dan format jawaban, tanpa mencantumkan nama tabel, rumus, maupun langkah penyelesaian. Bagian `output_schema` memuat JSON Schema yang menetapkan atribut, tipe data, serta nilai status yang diperbolehkan dalam jawaban. Instruksi di dalam `output_schema` juga mengatur pemakaian ejaan nama sesuai data yang dibaca, aturan pembulatan angka, serta pengurutan elemen array. Sebagai contoh, Tabel 3.6 menampilkan prompt T2-C1 yang dipakai pada pengujian. Prompt tersebut tidak menyebutkan jumlah hari yang digunakan untuk menghitung LHR maupun cara menangani hari tanpa laporan.

<!-- frozen: tabel-3-6 -->
