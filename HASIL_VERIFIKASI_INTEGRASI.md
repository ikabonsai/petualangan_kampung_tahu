# Verifikasi Integrasi Level 1 Ceria

- Seluruh 10 JPG, `level1.mp4`, dan 8 file WAV dari ZIP Level 1 ceria **identik secara SHA-256** dengan sumber.
- Dari 51 file ZIP proyek Level 1–5, 47 file **identik secara byte** dengan proyek awal; hanya `assets/index.html`, `MainActivity.java`, `app/build.gradle`, dan `README.md` yang berubah untuk menghubungkan Level 1, lifecycle Android, versi aplikasi, dan petunjuk.
- Video `full.mp4`, 34 still gambar Level 1–5, seluruh tabel adegan, dan kode logika kuis Level 2–5 dari ZIP awal tidak dimodifikasi.
- Pemeriksaan interaktif berbasis Playwright menggunakan iframe in-memory (sandbox ini melarang browser menavigasi local file/localhost):
  - Delapan SFX Level 1 terpetakan; navigasi MULAI, panah, LANJUTKAN, dan MASUK KE KEBUN berhasil melalui fungsi aslinya.
  - Jawaban B salah → COBA LAGI! → pertanyaan; jawaban A benar → tombol AMBIL BINTANG! → progres 1 → peta Level 2.
  - Logika Level 2, 3, 4, dan 5 dari kode awal semuanya lolos tes.
  - Level 1 dapat dibuka ulang dari ikon asli pada peta.
  - Tidak ada exception JavaScript selama pengujian logika tersebut.
- **Batas pengujian:** sandbox browser tidak mengizinkan playback MP4/WAV lewat navigasi file/localhost, dan tidak tersedia Android SDK/Gradle untuk membangun APK. Karena itu, kinerja video, audio pada HP, navigasi sentuh di WebView Android, dan instalasi APK **belum tervalidasi langsung**. Pengujian pada ponsel Android tetap diperlukan.
