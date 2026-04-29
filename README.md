Queue & Ticket Counter Simulation (Python)
📌 Deskripsi
Program ini merupakan implementasi struktur data Queue (FIFO) dan simulasi Ticket Counter menggunakan Python.
Dibuat untuk menyelesaikan Latihan Bab 8 pada mata kuliah Struktur Data.

Program mencakup:

Analisis kompleksitas waktu

Operasi queue (enqueue & dequeue)

Simulasi antrian penumpang

Reverse queue

Studi eksperimen sederhana

🧠 Konsep yang Digunakan
Queue (First In First Out)

Simulasi sistem antrian

Kompleksitas waktu (Big-O)

Random simulation

📂 Struktur Program
.
├── main.py
└── README.md
⚙️ Fitur Program
Implementasi Queue dari nol

Soal 2: Enqueue kelipatan 3

Soal 3: Enqueue & Dequeue dengan kondisi

Soal 4: Class Passenger & TicketAgent

Soal 5: Simulasi ticket counter (detik)

Soal 6: Reverse Queue (membalik antrian)

▶️ Cara Menjalankan
Pastikan Python 3 sudah terinstall

Jalankan program:

python main.py
🧪 Contoh Output
=== SOAL 2 ===
Isi Queue: [0, 3, 6, 9, 12, 15]

=== SOAL 3 ===
Isi Queue: [6, 9, 12, 15]

=== SOAL 6 (REVERSE QUEUE) ===
Sebelum: [1, 2, 3, 4, 5]
Sesudah: [5, 4, 3, 2, 1]

=== HASIL SIMULASI ===
Jumlah Penumpang: 50
Sisa Antrian: 0
Rata-rata Waktu Tunggu: 120.50 detik
📊 Kompleksitas Waktu
Operasi	Kompleksitas
enqueue	O(1)
dequeue	O(1)
run()	O(m × n)
📈 Kesimpulan Simulasi
Jika waktu pelayanan lebih lama dari kedatangan → antrian meningkat

Penambahan agent mempercepat pelayanan

Sistem lebih optimal dengan jumlah agent lebih banyak

👨‍💻 Author
Muhammad Dava Desvilano
NIM: 25091397048
Manajemen Informatika

📄 Lisensi
Digunakan untuk keperluan pembelajaran / tugas kuliah.
