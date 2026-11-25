### 2.3.1. Tool dan Model Context Protocol

*Tool* adalah fungsi yang dapat dipanggil agen, misalnya untuk membaca skema atau mengambil data. Deskripsi *tool* menjelaskan fungsi, parameter *input*, dan *output* yang dikembalikan (Anthropic, 2025).

Anthropic (2025) menyarankan agar *tool* disesuaikan dengan tugas agen dan memiliki fungsi yang mudah dibedakan. Jika beberapa *tool* memiliki fungsi yang tumpang tindih, agen dapat kesulitan menentukan *tool* yang sesuai. Penggunaan *tool* juga perlu diuji pada tugas yang relevan.

Pada akses basis data, daftar tabel dan *view* membantu agen memilih sumber data. Skema menjelaskan kolom dan hubungan antartabel, sedangkan nilai yang akan dianalisis diperoleh dengan membaca data. Sebagai contoh, BridgeScope menyediakan fungsi untuk memperoleh skema dan menjalankan *query* pembacaan data. Untuk basis data dengan banyak objek, BridgeScope memungkinkan agen memperoleh nama tabel dan *view* terlebih dahulu, lalu meminta rincian objek yang diperlukan secara terpisah (Weng dkk., 2026).

*Model Context Protocol* (MCP) menghubungkan aplikasi yang menjalankan agen dengan server penyedia *tool* dan sumber informasi. Dalam MCP, *host* mengelola interaksi dengan model dan konteks percakapan. *Client* di dalam *host* menangani komunikasi dengan server. Setiap *client* terhubung dengan satu server, sedangkan satu *host* dapat menjalankan beberapa *client* (Model Context Protocol, 2026).
