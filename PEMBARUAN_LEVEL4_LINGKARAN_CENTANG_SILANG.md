# Level 4 — Lingkaran Hijau, Centang, Silang Merah, dan Jawaban Langsung

**Sumber:** proyek `Proyek_Android_Kampung_Tahu_Level3_9_Tahu_Contoh_Tetap.zip` dan anotasi pengguna tanggal 14 November 2026.

## Interaksi kuis

- **Tahu isi (pilihan kanan atas)**: jawaban **benar**, muncul lingkaran dan checklist hijau serta suara `benar.wav`, lalu tanda tersebut tetap terlihat.
- **Tahu Bakso (pilihan kiri bawah)**: jawaban **benar**, muncul lingkaran dan checklist hijau serta suara `benar.wav`, lalu tanda tersebut tetap terlihat.
- **Mie Goreng, Gethuk, dan Soto**: jawaban **salah**, muncul lingkaran dan silang merah disertai `salah.wav`; sekitar **800 ms kemudian** tanda merah hilang dan gambar kembali seperti semula. Tanda benar lain yang sudah dipilih tidak hilang.
- Setelah **kedua jawaban benar** dipilih (tanpa perlu menjawab item salah), game menahan kedua centang sekitar **900 ms**, kemudian otomatis memasuki adegan **HEBAT! (`lv4_yes`)**. Tombol asli **AMBIL BINTANG!** pada adegan hasil benar tetap berfungsi dan membuka Level 5.
- **Tombol “Lihat Jawaban” tidak tampil dan tidak bisa diklik** pada kuis Level 4. Tidak ada tombol konfirmasi baru.

## Mempertahankan sumber visual

- Video lengkap `full.mp4` dan gambar asli `stills/lv4_quiz.jpg` tetap **tanpa perubahan**.
- Agar tombol yang terlanjur menyatu ke video tidak tampil, layar interaktif Level 4 menggunakan `stills/lv4_quiz_nobutton.jpg`, yaitu **frame langsung dari MP4 asli pada sekitar detik 183,1**, sebelum tombol tersebut muncul, dengan semua objek makanan dan label masih utuh. Frame ini ditahan saat kuis berlangsung, sedangkan audio kuis tetap berasal dari video.
- Lingkaran dan centang/silang digambar pada **kanvas transparan**, hanya ketika pemain memilih. Tidak ada perubahan desain karakter, tombol lain, makanan, atau tema.
- Kotak Gethuk secara visual memiliki motif centang bawaan dalam gambar; itu tetap merupakan desain makanan yang sudah ada di MP4 dan **bukan tanda benar dari sistem permainan**. Pilihan Gethuk dinilai salah sesuai anotasi.
- Level 1 (versi SFX Ceria), Level 2 (nomor urutan), Level 3 (9 tahu drag-and-drop dengan dua contoh tetap), Level 5, dan END tidak diubah mekanismenya.

## Pengujian

1. Semua 3 jawaban salah menampilkan simbol merah dan menghapusnya setelah ±800 ms tanpa berpindah adegan.
2. Dua pilihan benar memunculkan simbol hijau yang tetap terlihat; setelah keduanya terpilih game masuk `lv4_yes` tanpa tombol konfirmasi.
3. Efek `benar.wav`, `salah.wav`, dan `bintang.wav` dipanggil dengan benar.
4. Tombol AMBIL BINTANG di scene hasil benar tetap menyimpan progres dan membuka level berikutnya.
5. Pengujian otomatis game Level 1–5 dan END tetap lulus. Browser/DOM tests tidak menggantikan pengujian APK di perangkat Android nyata.

## Cara uji

Ekstrak ZIP, buka `KampungTahu_Full_Interactive` di Android Studio untuk kompilasi APK, atau jalankan `python -m http.server 8000` di folder `app/src/main/assets` untuk pratinjau melalui browser. Pengujian audio/video asli harus dilakukan juga pada perangkat target. APK belum tersedia dalam paket sumber ini.
