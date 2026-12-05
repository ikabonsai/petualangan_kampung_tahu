# Penambahan Video Petunjuk dan Tombol — Perubahan Terbatas

## Proyek acuan tunggal
`Proyek_Android_Kampung_Tahu_Level1-5_Nama_Pemain_Piala_END(1).zip`, sesuai permintaan pengguna tanggal 5 Desember 2026. Tidak menggunakan revisi Level 2/hasil migrasi sebelumnya.

## Yang ditambahkan
- **Video asli** `slide4 petualangan dikampung tahu.mp4` berdurasi 5 detik, 1280×720, H.264 (tanpa audio), disalin tanpa perubahan menjadi `app/src/main/assets/intro_guide/slide4.mp4`.
- Video Petunjuk dimainkan satu kali pada awal petualangan baru, **setelah intro Level 1 dan pengisian nama**, sebelum halaman judul. Jika nama sudah ada, petunjuk dimainkan seusai intro. Apabila progres sudah tersimpan dan pengguna langsung melanjutkan dari peta, intro/petunjuk tidak diputar ulang (mengikuti pola game asli).
- Frame pertama ditampilkan sampai video siap; ketika selesai, frame terakhir ditahan agar tidak ada layar kosong. Untuk melanjutkan, tekan **MULAI PETUALANGAN** kuning atau salah satu panah hijau pada video Petunjuk.
- Empat gambar tombol diambil langsung dari frame terakhir video Petunjuk: **MULAI PETUALANGAN**, **panah hijau Lanjut**, **Kembali kuning**, dan **Ulangi**. Ditempatkan berkelompok di pojok kanan atas setelah Petunjuk selesai.
- Suara tombol tetap memakai efek audio bawaan game; tidak ada suara/audio tambahan untuk MP4 Petunjuk karena video aslinya tidak memiliki jalur audio.

## Tombol pojok kanan atas
- **MULAI PETUALANGAN:** membuka level berikutnya dari peta; pada halaman judul Level 1, masuk ke tujuan belajar.
- **Lanjut (panah hijau):** menggunakan tombol lanjut pada adegan yang memang memiliki navigasi; tidak boleh melompati kuis atau klaim bintang.
- **Kembali:** kembali ke adegan sebelumnya yang sesuai; tidak menghapus progres.
- **Ulangi:** membuka ulang kuis Level 1–5 ketika sedang berada di kuis atau halaman hasil; tidak mengubah jawaban atau skor yang sudah tersimpan.
- Tidak ada gambar Home baru, karena video Petunjuk yang diberikan hanya berisi empat jenis ikon tersebut. Kontrol Home yang ada sebelumnya di adegan asli tetap dipertahankan.

## Yang dijaga tetap sama
- Kedua MP4 lama `full.mp4`, `level1/level1.mp4` dan seluruh gambar/stills/sfx Level 1–5.
- Seluruh 9 tahu drag-and-drop Level 3, nomor urutan Level 2, permainan Level 4–5, hasil benar/salah, piala/nama pemain, dan posisi jeda video lama.
- Yang dimodifikasi hanya `app/src/main/assets/index.html` dan `app/src/main/assets/level1/index.html` untuk membuka Petunjuk baru dan menghubungkan tombol ke navigasi yang sudah ada. Tidak ada perubahan aturan kuis maupun file Android native.

## Pengujian
- Tes skrip JavaScript kedua HTML: PASS.
- Tes alur intro → nama → Petunjuk → judul, tombol pada Petunjuk, empat tombol navigasi saat Level 1/Level 2: PASS (simulasi Chromium dengan iframe in-memory; pembatasan sandbox mencegah akses localhost/file untuk playback video aktual).
- Tes regresi dari proyek asli: seluruh Level 1–5 termasuk 9 tahu, kuis urutan, soal benar/salah dan END: PASS.
- Tes 48 aksi suara dan semua hotspot LANJUTKAN yang sudah ada: PASS.
- Integritas ZIP sumber dan berkas media lama diverifikasi memakai SHA-256; **89 dari 91 berkas asli tidak berubah satu byte**, dua HTML berubah hanya untuk integrasi ini.
- MP4 Petunjuk asli diuji metadata menggunakan ffprobe, tetapi suara/video pada perangkat Android fisik **belum diuji**, dan APK **belum dikompilasi**.

## Coba dari awal
Buka di browser privat atau hapus penyimpanan progres (`kt_full_progress`) dan nama (`kt_player_name_v1`) lalu muat ulang halaman. Ekstrak ZIP sebelum membuka game. Untuk pemutaran video lebih lancar, jalankan server lokal di folder `app/src/main/assets` (`python -m http.server 8000`) lalu buka `http://localhost:8000/index.html`.
