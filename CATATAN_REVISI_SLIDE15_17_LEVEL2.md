# Penggantian Dua Video Level 2 — Slide 15 & Slide 17

**Basis proyek:** `Proyek_Kampung_Tahu_Level1_Slide7_Transisi_Halus.zip` (unggahan terbaru pengguna).

**Video dari pengguna:**

- `slide15 petualangan dikampung tahu.mp4` — durasi **54,570 detik**, 1280×720 H.264 + AAC. Menjadi video lengkap materi pembuatan tahu di adegan `lv2_process`.
- `slide17 petualangan dikampung tahu(1).mp4` — durasi **5,000 detik**, 1280×720 H.264, tanpa trek audio. Menjadi video kuis enam pilihan `lv2_quiz`.

## Perubahan hanya pada Level 2

1. Kedua MP4 ditambahkan **tanpa transcoding** di folder `app/src/main/assets/level2/`. Video utama `full.mp4`, video intro `slide7`, dan seluruh aset level lain tetap persis seperti ZIP acuan.
2. Setelah Level 2 dibuka, tombol yang sudah ada masuk ke video Slide 15. **Tidak dipotong sebelum selesai.** Setelah video berhenti pada frame akhir, pemain menekan **panah hijau di pojok kanan atas** untuk mulai video Slide 17. Tidak ditambahkan hotspot tak terlihat di pojok kanan bawah.
3. Slide 17 dimainkan penuh selama lima detik, kemudian ditahan sebagai layar soal. Saat menyentuh salah satu dari enam gambar, **lingkaran kosong di kanan atas gambar itu berisi nomor sesuai urutan sentuhan**, mulai 1 sampai 6. Tidak ada angka dalam gambar video asli; semua angka merupakan lapisan interaktif.
4. Kunci jawaban dari anotasi pengguna sebelumnya (sesuai susunan gambar dalam Slide 17): **atas kiri → bawah kiri → atas tengah → bawah kanan → atas kanan → bawah tengah**, atau indeks 0,3,1,5,2,4. Setelah pilihan ke-6, sistem tetap menampilkan hasil benar/salah seperti sebelumnya.
5. Video Slide 15 dan Slide 17 dimainkan oleh satu pemutar khusus Level 2. Saat berpindah, pemutar lain dihentikan dan gambar diam dari sumber ditampilkan sampai video baru siap, sehingga tidak ada dua suara video yang berjalan bersamaan atau frame salah yang tampak saat pergantian sumber.
6. Tombol navigasi asli dari halaman Petunjuk diposisikan pada **bagian bawah kanan hanya ketika kuis Slide 17 sedang tampil**, supaya tidak menutupi lingkaran nomor pada gambar kanan atas. Aset/fungsi tombol tetap sama; di semua adegan lain posisinya tetap di atas kanan.
7. Posisi area sentuh enam gambar dan angka lingkaran disesuaikan dengan video Slide 17. Mekanisme penilaian, retry, bintang dan suara benar/salah tidak diubah.

## Tidak diubah

- Perkenalan, Petunjuk Permainan, Slide 7 Level 1, nama pemain, video utama, progres dan bintang.
- Drag-and-drop 9 tahu Level 3; lingkaran dan silang Level 4; garis menuju kedelai Level 5; piala END.
- Berkas gambar/video/audio asli di level lainnya.

## Uji

- Sintaks JavaScript: berhasil.
- Browser Chromium dengan kedua file MP4 asli: pemutaran Slide 15 dan Slide 17 berhasil, pemutar utama tetap berhenti, gambar jeda terlihat pada akhir video, navigasi panah hijau menuju kuis, enam pilihan memicu hasil benar.
- Pengujian logika `tests/browser_logic.py`: lulus untuk Level 1–5 serta END.
- Pengujian suara `tests/sound_effects_lv2_end.py`: lulus, termasuk pilihan kuis dan bintang.
- Tes khusus pemutaran `tests/test_slide15_slide17_media.py`: lulus di Chromium lokal dengan intersepsi media.
- **Belum dikompilasi menjadi APK atau diuji di HP fisik.**
