> **BARU — Identitas Petualang:** sesudah perkenalan Level 1, pemain diminta mengisi nama, muncul sapaan **Hai, [nama pemain]** pada setiap adegan dan nama tercetak secara dinamis di kotak piala saat END. Nama disimpan secara lokal. Rincian: `FITUR_NAMA_PEMAIN.md`.

> **PEMBARUAN — TOMBOL LANJUTKAN LEVEL 3–4:** Area sentuh kini berada tepat pada tombol yang terlihat di video, bukan pada sudut kanan bawah. Demonstrasi Level 3 juga berhenti menunggu LANJUTKAN. Pembuka Level 5 memang otomatis ke kuis karena tidak ada tombol LANJUTKAN di MP4. Lihat `PERBAIKAN_TOMBOL_LANJUTKAN_LEVEL3_4_5.md`.

> **PEMBARUAN TERBARU — Sound Effect Ceria di Level 2–5 dan END:**
> Delapan efek WAV bawaan Level 1 kini juga digunakan pada tombol MULAI, LANJUTKAN, panah, kuis, bintang, coba lagi, serta akhir game. Preferensi suara antara Level 1 dan peta Level 2–5 tersinkronisasi. **Tidak ada perubahan visual dan modul Level 1 tetap identik.** Lihat `CATATAN_PEMBARUAN_EFEK_SUARA_LEVEL2_5_END.md` dan `HASIL_PENGUJIAN_EFEK_SUARA_LEVEL2_5_END.md`.

> **PEMBARUAN PENTING — PROYEK GABUNGAN (Level 1 Ceria + Level 2–5):**
> Level 1 lama kini digantikan dengan modul Level 1 dari `Petualangan_Kampung_Tahu_Level1_SFX_Ceria_Sringg.zip`.
> Delapan efek suara ceria dari ZIP pertama tetap digunakan. Setelah pemain menyentuh
> **AMBIL BINTANG!**, aplikasi menuju peta yang membuka Level 2. Rincian ada di
> `CATATAN_INTEGRASI_LEVEL1_CERIA.md`. Uraian Level 1 dalam dokumen audit
> lama adalah catatan historis sebelum penggabungan.

# Petualangan di Kampung Tahu — Prototipe interaktif Level 1–5

**Status:** alpha yang dapat dipratinjau; **belum merupakan APK terkompilasi**.

## Sumber aset dan prinsip

- `app/src/main/assets/full.mp4` adalah salinan **byte-for-byte** dari `FULL LEVEL Petualangan Di Kampung Tahu.mp4` pengguna (4:03,37; 1280×720; 30 FPS).
- Semua tampilan layar jeda `stills/*.jpg` diekstrak dari frame video tersebut.
- Tidak membuat tombol, karakter, latar, menu, atau ikon baru di atas permainan. Yang ditambahkan hanya area klik transparan serta pembesaran singkat pada cuplikan gambar asli saat memilih.
- Lima level, percabangan benar/salah, bintang/progres, coba lagi, dan penutup piala terhubung pada prototipe.
- **Aturan jawaban Level 3 dan Level 5 masih interpretasi awal**, perlu konfirmasi dari pemilik materi. **Gethuk pada Level 4 telah diberi tanda centang di gambar video, tetapi biasanya tidak berbahan tahu.** Jangan pakai untuk penilaian siswa resmi sebelum diverifikasi.

## Pratinjau di komputer

1. Ekstrak seluruh folder proyek tanpa memindahkan MP4.
2. Buka `app/src/main/assets/index.html` menggunakan Chrome/Edge. Untuk kompatibilitas pemutaran video/seek yang lebih baik, jalankan server lokal:

   ```bash
   cd app/src/main/assets
   python -m http.server 8000
   ```
   Lalu buka `http://localhost:8000` (atau `http://localhost:8000/index.html`).
3. Jika pemutaran suara otomatis diblokir browser, sentuh gambar video sekali untuk memulai.
4. Gunakan **tombol asli yang tampak dalam frame**, bukan kontrol baru.
5. Progres disimpan lokal (`localStorage`); setelah berhasil, layar peta membuka level berikutnya. Tombol peta `MULAI PETUALANGAN` menuju level berikutnya. Level yang telah terbuka dapat diputar ulang dengan mengetuk gambar levelnya.

**Catatan mekanisme yang tidak dapat diselesaikan hanya dari MP4:**
- Level 2: urutan pemilihan enam kartu direkam secara internal; pada video tidak ada angka langkah yang bisa ditampilkan sebagai hasil klik. Kartu yang dipilih dibesarkan sedikit memakai potongan frame asli sebagai umpan balik, lalu otomatis dinilai setelah enam kartu unik.
- Level 3: dua baki tahu diperlakukan sebagai opsi; baki kiri dianggap jawaban benar **sementara** karena video tidak memberikan aturan eksplisit yang dapat dikonfirmasi.
- Level 4: jawaban pemrograman yang digunakan adalah `Tahu isi` dan `Tahu Bakso`. Centang bawaan pada gambar `Gethuk` tetap terlihat, dan merupakan ketidaksesuaian edukatif yang perlu diputuskan pemilik materi.
- Level 5: jawaban sementara untuk hasil olahan kedelai adalah tempe/keripik tempe, kecap, tahu, tempe bungkus daun, dan susu kedelai. Ini belum tervalidasi dari instruksi eksplisit dalam video.

## Menjadi APK Android

1. Di komputer, pasang Android Studio, SDK Android 35, Java/JDK 17, dan Gradle 8.9.
2. Paket sumber belum menyertakan `gradle-wrapper.jar` dan skrip wrapper terbangun; jika belum ada instalasi Gradle, instal Gradle 8.9 terlebih dahulu atau inisialisasi wrapper menggunakan Gradle yang tersedia:
   ```bash
   gradle wrapper --gradle-version 8.9
   ```
3. Buka direktori `KampungTahu_Full_Interactive` di Android Studio; sinkronkan Gradle.
4. Bangun `Build > Build Bundle(s) / APK(s) > Build APK(s)` atau jalankan `./build_apk.sh` (jika Gradle tersedia).
5. APK debug hasil kompilasi: `app/build/outputs/apk/debug/app-debug.apk`.
6. **Wajib tes di ponsel fisik** Android: pemutaran MP4 lokal di WebView, perpindahan titik video, audio, posisi sentuh pada berbagai rasio layar, penyimpanan progres, pengulangan, serta instalasi aplikasi dengan MP4 sekitar 105 MB.

Di lingkungan pembuatan paket ini **tidak tersedia Android SDK maupun Gradle**, sehingga **APK tidak dikompilasi**. Paket merupakan proyek sumber siap dibuka, bukan bukti lolos uji perangkat.

## Isi proyek

- `app/src/main/assets/full.mp4` — video asli, tidak dimodifikasi.
- `app/src/main/assets/stills/` — 34 gambar diam asli untuk jeda interaktif.
- `app/src/main/assets/index.html` — prototipe interaktif offline, cocok untuk pratinjau browser dan runtime Android WebView.
- `app/src/main/assets/scenes.json` — 34 peta titik video dan posisi hold.
- `app/src/main/java/id/kampungtahu/fullgame/MainActivity.java` — aplikasi Android fullscreen untuk memuat prototipe dari assets.
- `AUDIT_ADEGAN_DAN_INTERAKSI.md` — tabel audit, interaksi, kekurangan, dan rencana perbaikan.
- `tests/browser_logic.py` — tes fungsi dasar memakai Chromium + Playwright (jika tersedia).

**Perlu dicatat:** ini prototipe yang memprioritaskan kesetiaan pada MP4. Tidak ada jaminan kompatibilitas semua HP sampai APK dikompilasi dan diuji fisik.

## Tambahan Level 3 — 14 November 2026
Level 3 kini memakai **drag-and-drop tahu putih ke anak laki-laki (kiri)** dan **tahu kuning ke anak perempuan (kanan)**. Pilihan salah kembali ke asal dengan `salah.wav`; pilihan benar menetap dengan `benar.wav`. Lihat `PEMBARUAN_LEVEL3_DRAG_DROP.md`. Gambar/animasi/video asli dan modul Level 1 Ceria tetap disertakan.

## Revisi Level 3 terbaru — 9 tahu sesuai anotasi

Contoh tahu pada dua nampan tetap terlihat. Kini ada **5 tahu putih + 4 tahu kuning** yang dapat diseret; benar menetap dengan suara `benar.wav`, salah kembali ke asal dengan `salah.wav`. Setelah sembilan tahu benar, permainan menampilkan `HEBAT!`. Lihat `PEMBARUAN_LEVEL3_SEMBILAN_TAHU.md`.

## Pembaruan Level 4 — jawaban langsung dan penanda warna

Level 4 sekarang langsung memberi umpan balik saat gambar makanan disentuh: **Tahu isi** dan **Tahu Bakso** memperoleh lingkaran/centang hijau, sementara **Mie Goreng**, **Gethuk**, dan **Soto** mendapat lingkaran/silang merah yang hilang otomatis. Tidak ada tombol “Lihat Jawaban”; setelah keduanya benar, game otomatis menuju **HEBAT!**. Baca `PEMBARUAN_LEVEL4_LINGKARAN_CENTANG_SILANG.md` untuk rincian dan batasan.

## Pembaruan Level 5 — 14 November 2026

Level 5 kini menggunakan **kedelai di tengah** sebagai tujuan garis penghubung. Kelima makanan berbahan kedelai akan mendapat **garis hijau yang tetap terlihat + suara benar** saat disentuh. Empat pilihan salah memunculkan **garis merah dan silang sementara sekitar 1,8 detik + suara salah**. Tombol **Lihat Jawaban** tidak muncul; setelah lima pilihan benar, game otomatis menuju **HEBAT! → AMBIL BINTANG! → END**. Keranjang tahu menampilkan tahu putih dan tahu kuning. Seluruh level sebelumnya dipertahankan. Detail: `PEMBARUAN_LEVEL5_GARIS_KEDELAI.md`.
