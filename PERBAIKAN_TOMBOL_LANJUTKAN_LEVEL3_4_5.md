# Perbaikan posisi sentuhan tombol Level 3, 4, dan pengecekan Level 5

Sumber: proyek ZIP `Proyek_Android_Kampung_Tahu_Level1-5_Revisi_Level5_Garis_Kedelai.zip` dan screenshot anotasi terbaru. Seluruh koordinat mengacu pada resolusi video 1280×720 dan menyesuaikan skala tampilan di perangkat Android.

## Masalah yang ditemukan
Area sentuh pada **Level 3** dan **Level 4** berada jauh di kanan bawah, sedangkan gambar tombol berada di tengah bawah. Akibatnya, menyentuh tulisan/tombol asli tidak berfungsi dan menyentuh area kosong justru mengubah adegan. Di Level 3 bagian demonstrasi, tombol **Lanjutkan** terlihat tetapi pindah ke kuis justru dilakukan otomatis oleh batas waktu video.

## Perbaikan

| Adegan | Tombol yang tampak | Area sentuh baru (x1, y1, x2, y2) | Tujuan |
| --- | --- | --- | --- |
| `lv3_intro` | LANJUTKAN ungu, tengah bawah | 484,592,813,702 | `lv3_demo` |
| `lv3_demo` | LANJUTKAN ungu, tengah bawah | 481,594,807,701 | `lv3_quiz` |
| `lv4_intro` | MASUK WARUNG ungu, tengah bawah | 496,534,982,661 | `lv4_continue` |
| `lv4_continue` | LANJUTKAN hijau, tengah bawah | 471,540,820,650 | `lv4_quiz` |

- Setiap sentuhan pada tombol asli mengaktifkan sound effect yang sudah ada (`lanjutkan.wav` atau `mulai.wav`) serta memindahkan ke adegan yang benar.
- Tombol dapat ditanggapi ketika tampil saat video dimainkan maupun sesudah video berhenti di frame asli. Pada `lv4_continue`, tombol baru dapat diklik saat tampil mendekati akhir video, untuk menghindari skip sebelum tombol terlihat.
- Pojok kanan bawah yang kosong tidak lagi menjadi hotspot alternatif.
- `lv3_demo` sekarang menunggu tombol **LANJUTKAN**, tidak lagi memindahkan pemain ke kuis secara otomatis.
- `lv5_intro` pada **MP4 sumber tidak memperlihatkan tombol LANJUTKAN**; adegan ini memang **otomatis menuju kuis** setelah narasi. Karena hanya memakai tombol visual asli, tidak dibuat hotspot atau tombol baru yang tidak ada di video.

## Berkas yang diperbarui
- `app/src/main/assets/index.html`: area sentuh, sound effect, logika pindah adegan.
- `app/src/main/assets/scenes.json`: sesuaikan `lv3_demo.then` menjadi `wait`.
- `tests/sound_effects_lv2_end.py`: tes sound effect sesuai tombol yang benar.
- `tests/test_lanjutkan_hotspots.py`: tes langsung pada hotspot asli, area kosong, dan kondisi pemutaran.

**Tidak diubah:** MP4, semua JPG/PNG, delapan WAV, Level 1 SFX Ceria, penomoran Level 2, sembilan tahu drag-and-drop Level 3, lingkaran centang/silang Level 4, garis kedelai Level 5, bintang, maupun END.

## Hasil pemeriksaan
- Tes klik menggunakan koordinat asli: lulus untuk keempat tombol, dan area pojok kanan bawah tidak melakukan navigasi.
- Tes tombol selama video berjalan: lulus untuk Level 3 dan pembuka Level 4.
- Tes mirip sentuhan Android pada layar 915×412 dan 800×480: lulus.
- Tes logika seluruh level dan tes efek suara: lulus.
- **Belum** dikompilasi menjadi APK atau diuji di perangkat fisik; Android Studio dan SDK diperlukan untuk langkah tersebut.
