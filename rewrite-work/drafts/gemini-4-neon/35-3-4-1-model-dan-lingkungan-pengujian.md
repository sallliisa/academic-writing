### 3.4.1. Model dan Lingkungan Pengujian

Muse Spark 1.3 dan DeepSeek v4 Flash (`DeepSeek-V4.1-Flash-1017`) dijalankan melalui OpenCode pada Cloudflare OS (Cloudflare, 2026). Pengaktifan maupun penonaktifan konteks bisnis dalam pengujian diatur melalui Cloudflare OS sebagai lingkungan kerja agen. Seluruh pengaturan model pada Tabel 3.8 dipertahankan tetap sama pada pengujian dengan dan tanpa konteks bisnis, sedangkan parameter sampling mengikuti nilai default dari masing-masing provider model.

<!-- frozen: tabel-3-8 -->

Gambar 3.2 menggambarkan alur pengujian untuk setiap model pada kondisi dengan dan tanpa konteks bisnis, termasuk tiga pengulangan untuk setiap kasus.

<!-- frozen: gambar-3-2 -->
