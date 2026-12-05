# Level 3 – Drag & Drop Tahu Putih / Tahu Kuning

Tanggal revisi: 14 November 2026.

## Tujuan
Memindahkan **tahu putih ke nampan anak laki-laki (kiri)** dan **tahu kuning ke nampan anak perempuan (kanan)** menggunakan sentuhan dan gerakan seret. Elemen visual berasal dari frame MP4 asli, bukan menggambar ulang tombol, karakter, atau objek tahu.

## Cara bermain
1. Masuk Level 3, tekan tombol LANJUTKAN asli sampai muncul Misi 3.
2. Seret tahu putih dari dekat rak di tengah atas ke nampan anak laki-laki sebelah kiri.
3. Seret tahu kuning yang berada di meja bagian bawah tengah ke nampan anak perempuan di kanan.
4. Tahu yang diletakkan ke tempat benar **menetap di nampan**, dengan efek `benar.wav` dari Level 1.
5. Tahu yang diletakkan ke tempat salah atau di luar nampan **kembali ke lokasi semula** (animasi singkat sekitar 260 ms), dengan efek `salah.wav` dari Level 1. Jika sentuhan dibatalkan sistem Android, tahu juga kembali tanpa memutar suara salah.
6. Setelah **kedua tahu benar**, animasi menuju layar keberhasilan `HEBAT!` asli setelah jeda 900 ms. Tekan `AMBIL BINTANG!` asli untuk membuka Level 4.

## Catatan gambar dan video
- `stills/lv3_quiz.jpg` dan `full.mp4` tidak diubah.
- Tiga aset turunan scene dibuat khusus untuk interaksi: `stills/lv3_drag_base.jpg` (tampilan nampan kosong), `stills/lv3_tofu_putih.png`, `stills/lv3_tofu_kuning.png`. Keduanya diekstrak dari still asli; area nampan yang sebelumnya telah berisi tahu direkonstruksi dari tekstur pada still yang sama. Tidak ada tombol/kontrol visual baru.
- Scene pertanyaan Level 3 menggunakan audio pengantar dari potongan MP4 sampai sekitar 151,96 detik. Efek kilauan yang semula berjalan otomatis dalam video setelah bagian ini tidak diputar, sebab keberhasilan sekarang bergantung pada tindakan pemain.
- Input menggunakan Pointer Events (mouse/layar sentuh) dan area koordinat resolusi 1280x720 yang diskalakan mengikuti perangkat.
- Efek suara yang digunakan semuanya WAV yang telah tersedia di proyek gabungan, dengan pengaturan mute bersama.

## Ruang lingkup
Level 1 versi Ceria, Level 2 dengan nomor urutan, Level 4, Level 5, peta level, audio lain, dan ending dibiarkan tanpa perubahan logika. Kuis Level 3 tidak lagi menggunakan metode ketuk jawaban kiri/kanan.

## Status uji
- Drag salah, benda kembali, dan efek salah: lolos di browser Chromium.
- Drag benar dua benda, efek benar, layar HEBAT, ambil bintang: lolos di browser Chromium.
- Perangkat Android fisik dan file APK final: **belum diuji / belum dikompilasi**.
