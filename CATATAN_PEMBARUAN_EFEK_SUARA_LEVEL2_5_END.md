# Pembaruan efek suara ceria untuk Level 2–5 dan END

**Dasar pengerjaan:** `Proyek_Android_Kampung_Tahu_Level1_Ceria_Gabungan_Level1-5.zip` yang dikirim pengguna.

## Yang berubah

Hanya logika penanganan sentuhan dan pemutaran suara di `app/src/main/assets/index.html` (aplikasi induk) yang diperbarui. Tombol, karakter, warna, desain, adegan, dan animasi TIDAK diganti. **Modul Level 1 (`level1/index.html`) dan file video asli tetap byte-identik dengan proyek gabungan sebelumnya.**

Suara WAV yang sama dengan Level 1 dipanggil oleh aplikasi induk langsung dari `level1/sfx/`, tanpa membuat file suara baru atau menggandakan berkas.

| Aksi yang disentuh | Efek dari Level 1 |
|---|---|
| MULAI / MULAI PETUALANGAN / pilihan level pada peta | `mulai.wav` |
| Panah maju dan kembali | `panah.wav` |
| LANJUTKAN dan perpindahan adegan melalui tombol asli | `lanjutkan.wav` |
| Pilihan kartu / pilihan jawaban yang belum dinilai | `sring.wav` |
| Jawaban benar | `benar.wav` |
| Jawaban salah | `salah.wav` |
| COBA LAGI / menghapus pilihan | `ulangi.wav` |
| AMBIL BINTANG / klaim hadiah | `bintang.wav` |
| Akhir animasi END | `benar.wav` (fanfare sekali per pemutaran) |
| Menyentuh layar END untuk kembali ke peta | `sring.wav` |
| Ikon suara yang terlihat pada peta | Ketika dinyalakan: `sring.wav`, ketika dimatikan: `panah.wav` sebelum hening |

Pengaturan suara Level 1 dan induk berbagi kunci tersimpan `kampungtahu_sound_enabled_ceria_v2`. Perubahan pada ikon suara di peta mengatur WAV dan audio video secara serentak. Setelah Level 1 selesai, setelan suara terakhir dari Level 1 diterapkan kembali pada aplikasi induk.

## Perilaku permainan yang dipertahankan

- Level 1: tetap versi ceria seperti ZIP sebelumnya, kuis pilihan A/B/C langsung ke benar/salah.
- Level 2: urutan enam pilihan yang sama; hasil akhir setelah keenam pilihan.
- Level 3: salah satu dari dua pilihan langsung dinilai.
- Level 4 dan Level 5: pilihan dapat ditandai/dibatalkan, `Lihat Jawaban` pada video tetap menjalankan penilaian.
- Bintang, peta progres, pengulangan, video penutup, dan transisi antarleveI tetap memakai alur proyek asal.

**Catatan:** kunci jawaban Level 3 dan 5 sebelumnya bersifat sementara. Gambar Gethuk bercentang pada materi Level 4 berpotensi tidak sesuai sebagai contoh makanan dari tahu. Pembaruan efek suara ini TIDAK mengubah isi atau jawaban tersebut.

## Cara menjalankan

Pratinjau di browser: buka `app/src/main/assets/index.html` sesudah ZIP diekstrak, atau gunakan server lokal agar pemuatan media lebih konsisten. Jangan memindah atau menghapus direktori `level1/sfx/`.

Android Studio: buka direktori `KampungTahu_Full_Interactive`, lakukan Gradle sync, lalu bangun debug APK menggunakan SDK dan Gradle yang sesuai. Ini masih proyek **sumber Android**, bukan APK terkompilasi.

**Batas pengujian:** logika sentuhan dan pemanggilan file WAV diuji memakai Chromium terotomasi. Berkas WAV juga diverifikasi sebagai audio PCM, dan pembacaan/pemutarannya diuji secara terisolasi di Chromium. Audio/video nyata dan respons layar pada perangkat Android fisik perlu dites setelah APK berhasil dibangun.
