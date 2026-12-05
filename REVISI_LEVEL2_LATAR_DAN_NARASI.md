# Revisi terbatas – Latar dan Narasi Kuis Level 2

Acuan: `Proyek_Kampung_Tahu_Level2_Slide15_dan_Slide17_Transisi_Halus.zip`.

## Permintaan yang diterapkan

1. Latar putih adegan kuis Level 2 diganti menjadi papan kayu, pemandangan desa, judul **KUIS URUTAN PEMBUATAN TAHU**, serta warna kartu kuis lama.
2. Enam foto proses dari Slide 17 terbaru tetap dipakai di bagian dalam kartu. Lingkaran kosong berada di sisi kiri atas kartu, sama seperti kuis lama.
3. Audio **9,73 detik** diambil dari bagian kuis Level 2 (107,82–117,55 detik) MP4 lama yang ada dalam proyek. Audio ini diputar saat Slide 17 dimulai; Slide 17 sendiri tidak memiliki trek audio.

## Bagian lain dipertahankan

- Slide 15 tidak diubah, tetap berjalan selama 54,57 detik.
- Slide 17 tidak diubah, tetap berjalan selama 5 detik. Gambar kuis gabungan tampil di depannya agar latar putih tidak muncul saat bermain.
- Kuis tetap memilih urutan lewat sentuhan 1–6 dan menggunakan aturan benar/salah yang sama.
- Tombol navigasi tetap memakai gambar tombol yang sama. Dalam layar kuis, posisinya kembali di kanan atas karena lingkaran nomor sekarang berada di kiri atas tiap kartu.
- Kuis Level 1, Level 3–5, END, semua video, gambar, narasi, efek suara, dan nama pemain lainnya tidak diubah.

## Sinkronisasi suara

- Suara kuis lama mulai bersama pemutaran Slide 17.
- Ketika Slide 17 berhenti di detik ke-5, gambar kuis masih tampil dan narasi bisa selesai tanpa menyela adegan.
- Jika pemain menyelesaikan soal lebih dahulu, narasi berhenti saat berpindah ke hasil benar/salah.
- Tombol mute juga mematikan narasi kuis, dan jeda aplikasi menghentikan sementara audio.

## Pengujian

- Pemeriksaan JavaScript `node --check`: lulus.
- Pemeriksaan kuis Level 1–5/END dan aksi efek suara: lulus.
- Video Slide 15 dan Slide 17, pembacaan audio asli, penahanan gambar, dan perpindahan ke hasil benar: lulus di Chromium terotomasi.
- Audio mulai diputar saat kuis, berhenti saat hasil muncul, dan mengikuti pengaturan mute.
- Audio/sentuhan secara fisik pada ponsel Android belum diuji. Berkas berupa proyek Android Studio, belum APK terkompilasi.
