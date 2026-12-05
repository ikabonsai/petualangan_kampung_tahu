# Fitur Nama Pemain — Petualangan di Kampung Tahu

## Alur yang diterapkan

1. Video perkenalan awal (Level 1) diputar seperti sebelumnya. **Begitu perkenalan selesai**, muncul formulir kayu bertuliskan *Siapa Nama Petualang Hebat?* dan kolom untuk mengetik nama.
2. Pemain **harus memasukkan nama yang tidak kosong** (maksimal 22 karakter) untuk melanjutkan. Sesudah mengisi nama dan menekan MULAI PETUALANGAN, game melanjutkan ke halaman judul dan kemudian ke Level 1 sesuai urutan semula.
3. Di pojok kiri atas tampil papan kecil bertema kayu bertuliskan **Hai, <nama pemain>**. Papan berada di atas semua layer video termasuk Level 1 dalam iframe, Level 2, Level 3, Level 4, Level 5, peta dan END.
4. Nama disimpan lokal (`localStorage`, kunci `kt_player_name_v1`) untuk pemakaian berikutnya. Jika sudah punya progres dari versi sebelumnya tetapi belum ada nama, formulir muncul pada awal kunjungan kembali sebelum permainan dapat disentuh.
5. Ketika animasi END sampai pada piala besar dengan kotak emas kosong (sekitar detik 241,6 dari MP4 penuh), nama yang sama ditampilkan **di tengah kotak emas itu** sampai ending berhenti. Nama piala bukan tulisan permanen pada video sehingga mengikuti nama siapa pun yang bermain.

## Ruang lingkup pengembangan

- Sumber: `Proyek_Android_Kampung_Tahu_Level1-5_Perbaikan_Tombol_Lanjutkan.zip`, versi terakhir yang diberikan pengguna.
- Modifikasi fungsi di `app/src/main/assets/index.html` serta jembatan pesan intro Level 1 di `app/src/main/assets/level1/index.html`.
- Tidak mengubah file MP4, delapan WAV, still JPG/PNG, karakter, soal, jawaban atau navigasi Level 2–5.
- Tidak memerlukan jaringan/internet dan tidak mengirim nama ke server.
- Android: formulir input HTML bekerja melalui keyboard perangkat. Aplikasi masih **proyek Android Studio**, bukan APK terkompilasi.

## Uji yang sudah dilakukan

- Form muncul tepat setelah `intro` selesai dan wajib diisi (spasi saja ditolak).
- Input sukses menampilkan sapaan, meneruskan Level 1 ke halaman judul, dan menyimpan nama via API penyimpanan lokal dalam pengujian.
- Nama tampil juga pada lapisan END, dipusatkan pada bidang plakat emas sesuai gambar sumber.
- Uji regresi Level 2, tombol/kuis level lain tetap disertakan.
- Browser test dijalankan dengan media iframe dalam memori karena pembatasan navigasi browser pengujian; pengalaman pemutaran audiovisual pada ponsel Android nyata perlu dicek.

## Catatan untuk perangkat dipakai bergantian

Nama otomatis diingat untuk pemain yang sama. Jika ingin mengganti pemain dari awal, hapus data aplikasi/situs dan mulai kembali; tindakan ini juga menghapus progres yang tersimpan. Mekanisme memilih profil banyak pemain belum ditambahkan.
