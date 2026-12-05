# Level 3 — revisi pengelompokan 9 tahu sesuai anotasi

## Yang sudah diperbarui

- **Satu tahu putih pada nampan anak laki-laki** dan **satu tahu kuning pada nampan anak perempuan** tetap terlihat sebagai CONTOH dan tidak dapat diseret.
- Lima tahu putih lain yang dilingkari merah di referensi dan empat tahu kuning yang dilingkari hijau kini merupakan sembilan objek interaktif (total 11 tahu terlihat termasuk kedua contoh).
- Tahu putih hanya benar apabila dijatuhkan di nampan anak laki-laki di kiri; tahu kuning hanya benar di nampan anak perempuan di kanan.
- Salah tempat atau di luar nampan: `salah.wav` lalu tahu kembali ke lokasi semula selama sekitar 260 ms.
- Benar: `benar.wav`, tahu menetap di posisi masing-masing dalam nampan.
- Setelah sembilan benda berhasil dikelompokkan: transisi ke tampilan `HEBAT!` asli setelah jeda 900 ms, kemudian `AMBIL BINTANG!` membuka Level 4.
- Drag dilakukan dengan mouse atau sentuhan (Pointer Events); tidak ada tombol visual baru.

## Perubahan aset dan kode

- `app/src/main/assets/index.html`: objek Level 3 diperluas dari dua menjadi sembilan, lokasi awal dan posisi di dalam nampan disesuaikan.
- `app/src/main/assets/stills/lv3_drag_base.jpg`: latar permainan Level 3 diturunkan dari frame asli. Sembilan tahu yang dapat diseret dipisahkan dari latar agar bisa bergerak secara mandiri. Dua tahu contoh **dipertahankan**.
- Sprite tahu putih dan kuning yang sudah ada pada proyek tetap digunakan, tanpa mengubah sprite asli.
- MP4 sumber, frame sumber `lv3_quiz.jpg`, modul Level 1, suara WAV, Level 2 yang memiliki angka urutan, Level 4, Level 5, dan END tidak diubah.

## Pengujian

- Uji mouse nyata melalui Chromium pada kesembilan benda: **lolos**.
- Uji jatuhkan tahu putih ke nampan perempuan dan tahu kuning ke nampan laki-laki: **keduanya salah, kembali, dan memicu efek suara salah**.
- Uji sembilan tahu ditaruh benar, semuanya menetap, lalu menuju `HEBAT!` dan `AMBIL BINTANG!` membuka Level 4: **lolos**.
- Tes regresi Level 1, 2, 4, 5, END serta efek suara: **lolos**.

**Status:** sumber Android Studio dan pratinjau HTML; APK belum dikompilasi dan pengujian sentuhan pada perangkat Android fisik masih diperlukan.
