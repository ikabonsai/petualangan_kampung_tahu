# Integrasi Level 1 Ceria ke Proyek Android Level 1–5

## File sumber
- **ZIP 1:** `Petualangan_Kampung_Tahu_Level1_SFX_Ceria_Sringg.zip` (menggantikan Level 1 lama).
- **ZIP 2:** `Proyek_Android_Game_Kampung_Tahu_Level1-5.zip` (proyek Android Level 1–5 sebagai dasar).

## Apa yang dipertahankan
- Seluruh file visual `stills/`, `level1.mp4`, dan delapan `sfx/*.wav` dari ZIP 1 disalin **tanpa diubah** ke `app/src/main/assets/level1/`.
- Seluruh berkas `full.mp4`, gambar `stills/` Level 2–5, serta aturan jawaban dan urutan Level 2–5 dari ZIP 2 dipertahankan.
- Tidak ada tombol atau gambar baru yang ditampilkan dalam game. Integrasi hanya menambahkan iframe tersembunyi secara visual, pemanggilan halaman Level 1, dan sinyal transisi saat tombol **AMBIL BINTANG!** dipilih.

## Alur gabungan
1. Instal dan jalankan aplikasi baru: otomatis terbuka perkenalan Level 1 ceria dari ZIP 1.
2. Semua SFX ceria, panah, LANJUTKAN, tombol asli dan pilihan A/B/C dari Level 1 tetap berfungsi seperti pada ZIP 1.
3. Jawaban **A. Kedelai** langsung menuju benar; B dan C menuju salah dan tombol **COBA LAGI!**.
4. Tekan **AMBIL BINTANG!**: SFX bintang diberi waktu ~1,3 detik agar terdengar, lalu peta dari proyek lengkap terbuka dengan **Level 2 sudah terbuka**. Bintang Level 1 tersimpan dalam progres.
5. Semua Level 2–5 mengikuti logika asli proyek Android Level 1–5, tanpa perubahan aturan jawaban atau visual.
6. Ketuk ikon Level 1 pada peta untuk mengulang Level 1 ceria dari pengantar level (tanpa mengulang perkenalan umum). Level 1 yang dijalankan secara mandiri tetap dimulai dari perkenalan seperti ZIP 1.
7. Setelah aplikasi ditutup dan dibuka kembali, progres disimpan dan pemain kembali ke peta level yang sudah terbuka.

## Lokasi penting
- `app/src/main/assets/index.html`: menu dan transisi Level 1 → Level 2–5.
- `app/src/main/assets/level1/index.html`: prototipe Level 1 dari ZIP 1, hanya mendapat jembatan integrasi dan opsi masuk ulang.
- `app/src/main/assets/level1/level1.mp4`: MP4 Level 1 identik dengan ZIP 1.
- `app/src/main/assets/level1/sfx/`: delapan WAV identik dengan ZIP 1.
- `app/src/main/assets/full.mp4`: MP4 penuh identik dengan ZIP 2.

## Pratinjau dan APK
Buka proyek dalam Android Studio, lalu gunakan **Build → Build APK(s)** untuk menghasilkan APK.
Pratinjau di komputer: jalankan server lokal di folder `app/src/main/assets` dengan
`python -m http.server 8000`, lalu buka `http://localhost:8000`.
Untuk mengulang tes dari nol, hapus data situs lokal (`localStorage`) pada alamat server tersebut.

**Status:** Proyek sumber gabungan; APK belum dikompilasi atau diuji di ponsel fisik. Kompilasi membutuhkan Android SDK dan Gradle.

**Catatan materi:** Seperti proyek sumber Level 1–5, kunci jawaban Level 3 dan Level 5 masih perlu divalidasi, dan gambar gethuk pada Level 4 masih memuat penanda yang berpotensi keliru.
