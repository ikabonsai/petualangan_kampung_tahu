# Pembaruan Level 5 — hubungkan makanan berbahan kedelai ke kedelai

Tanggal revisi: 14 November 2026.
Dasar proyek: `Proyek_Android_Kampung_Tahu_Level1-5_Level4_Centang_Silang_Tanpa_Lihat_Jawaban.zip`.

## Tampilan

Level 5 menggunakan frame asli MP4 pada detik 218,6, sebelum tombol **Lihat Jawaban** muncul. **Kedelai di tengah** tetap merupakan petunjuk utama. Isi keranjang tahu di kanan-bawah telur gulung sudah menggunakan visual **tahu putih dan tahu kuning** dari konsep ilustrasi yang disetujui pemilik proyek. Gambar permainan disimpan pada `app/src/main/assets/stills/lv5_quiz_interactive.jpg`.

Tidak ada tombol Lihat Jawaban pada tampilan Level 5 maupun pada interaksi. File `full.mp4` tidak diedit; hanya waktu tampilan klip Level 5 dibatasi pada detik 219,2 agar animasi jawaban otomatis dan tombol sumber yang muncul belakangan tidak mengganggu kuis interaktif. Saat audio cuplikan berjalan, frame interaktif ditahan.

## Perilaku yang diimplementasikan

**Jawaban benar (lima gambar yang dilingkari hijau oleh pengguna):**
1. Tempe bundar bagian atas
2. Kecap kedelai pada botol
3. Keranjang tahu putih dan kuning
4. Tempe berbungkus daun di kiri bawah
5. Susu kedelai di kanan bawah

Setiap sentuhan benar menghasilkan **garis melengkung hijau yang menyambung dari makanan terpilih ke kedelai di tengah** dan efek `benar.wav`. Garis hijau tetap terlihat selama kuis berjalan. Jawaban yang sudah benar tidak akan dihitung dua kali apabila disentuh kembali.

**Jawaban salah:** sosis, telur gulung, permen, dan sate. Ketika salah disentuh, tampil **garis merah ke kedelai serta tanda silang merah** dan terdengar `salah.wav`; semuanya hilang otomatis setelah sekitar **1,8 detik**. Pemain tetap berada pada soal dan garis hijau sebelumnya tidak ikut terhapus.

Kedelai di tengah bukan pilihan yang dapat ditekan. Setelah kelima makanan benar terhubung, layar menahan seluruh garis hijau sekitar 1 detik lalu otomatis menuju **`lv5_yes` (HEBAT!)**. Tombol asli **AMBIL BINTANG!** melanjutkan ke END dan menyimpan progres Level 5.

## Audio dan asset

- Semua sound effect memakai WAV yang telah ada dalam `level1/sfx/`, tanpa mengganti atau membuat efek baru.
- Video MP4 lengkap dan level 1 pendek, semua gambar sumber Level 1–4, serta seluruh gambar dan logika Level 3 dan Level 4 tetap dipertahankan.
- `VISUAL_REFERENSI_LEVEL5.png` di root proyek merupakan gambar ilustratif konsep yang disetujui. File itu **bukan** gambar yang dirender secara langsung ketika kuis dimulai, karena garis hijau dalam referensi sudah terlihat sejak awal. Kuis memakai frame interaktif yang bersih supaya garis baru muncul setelah jawaban benar.

## Status pengujian

- Uji browser Playwright: salah → garis merah + suara salah → hilang, lima benar → lima garis hijau + suara benar → HEBAT, tombol bintang → END: lulus.
- Pengujian browser regresi Level 1–5, Level 3 drag-and-drop, Level 4 penanda, dan sound effect: lulus.
- APK **belum dikompilasi**, audio dan video **belum diuji pada perangkat Android fisik**. Dibutuhkan Android Studio, Android SDK dan Gradle untuk membuat APK.
