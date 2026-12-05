# Penggantian video pembuka Level 1 — Slide 7

**Proyek acuan:** `Proyek_Android_Kampung_Tahu_Acuan_Asli_Plus_Petunjuk_dan_Tombol.zip`.

**Video terbaru dari pemilik proyek:** `slide7 petualangan dikampung tahu.mp4` (7,957 detik, 1280×720, H.264 + AAC).

## Perubahan yang dilakukan

1. Pada adegan Level 1 **Kebun Kedelai**, file `app/src/main/assets/level1/index.html` sekarang memutar `slide7_kebun_kedelai.mp4` yang merupakan salinan identik dari MP4 unggahan.
2. Hanya adegan pembuka `level_intro` yang menggunakan pemutar video tersendiri. `level1.mp4` yang lama tidak diubah dan tetap digunakan pada video perkenalan, kebun berikutnya, kuis, hasil benar, dan hasil salah.
3. Frame awal dan akhir diambil langsung dari Slide 7 untuk menutup jeda pemuatan dan menahan gambar setelah video selesai. **Video tidak dipotong otomatis**, melainkan dibiarkan selesai secara alami.
4. Di Slide 7 **tidak terdapat tombol MASUK KE KEBUN** yang ada pada video sebelumnya. Untuk lanjut, gunakan **tombol panah hijau di pojok kanan atas** yang memang telah tersedia pada proyek acuan. Tombol tersebut baru berfungsi setelah Slide 7 selesai, sehingga pemain tidak tanpa sengaja memotong animasi.
5. Saat masuk ke video kebun setelah Slide 7, pemutaran MP4 lama dimulai pada detik **45,10** (sebelumnya 44,92), karena beberapa frame sebelumnya masih menampilkan sisa tombol pembuka yang lama. Frame pertama kegiatan kebun disediakan sebagai pelindung seek agar tidak muncul gambar yang salah selama perpindahan.
6. Saat menekan Kembali dari kegiatan kebun, Slide 7 mulai lagi dari detik 0. Saat memutar Slide 7, audio dari video utama tidak diputar bersamaan. Setelan mute juga berlaku untuk kedua video.

## Tidak diubah

- Semua aset video/gambar/suara asli dari proyek acuan tetap disimpan dan tidak ditulis ulang.
- Logika kuis Level 1; angka urutan enam kartu Level 2; sembilan tahu drag-and-drop Level 3; kuis Level 4–5; bintang, progres; nama pemain; piala END; tombol dari video Petunjuk Permainan; dan pengaturan transisi level lainnya **tetap menggunakan proyek asal**.
- Tidak ada perubahan pada berkas `app/src/main/assets/index.html` (halaman utama game), pada Android Java, atau pada kode level lain.

## Hasil pengujian

- Sintaks JavaScript Level 1: **lolos pemeriksaan Node.js**.
- Pengujian pemutaran video nyata di Chromium dengan MP4 baru dan media uji untuk adegan sesudahnya: **lolos** (durasi 7,957 detik, stop pada akhir, panah diabaikan selama video berlangsung, panah sesudah selesai menuju farm, tidak ada pemutaran dua video bersamaan, dan Kembali mengulang video Slide 7 dari awal).
- Pengujian regresi proyek acuan: `browser_logic.py`, `sound_effects_lv2_end.py`, dan `test_lanjutkan_hotspots.py`: **lolos**.
- **Belum diuji pada HP Android fisik**; hasil tersebut masih merupakan proyek Android Studio, bukan APK.
