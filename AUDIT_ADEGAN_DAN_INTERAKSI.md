# Audit video — Petualangan di Kampung Tahu Level 1 sampai 5

**Sumber:** `FULL LEVEL Petualangan Di Kampung Tahu.mp4`, durasi 243,37 detik (04:03,37), 1280×720, 30 fps, H.264 + AAC.

## Temuan tentang urutan

Urutan besar di video ternyata sudah **mengalir dari perkenalan → LV1 → LV2 → LV3 → LV4 → LV5 → ending**. Ada satu kilasan singkat gambar Level 2 pada detik 0 dan beberapa bagian peta/progres yang diulang. Kekacauan terasa terutama karena video menggabungkan **hasil berhasil dan gagal** secara berurutan setelah setiap kuis; pada game, keduanya harus bercabang sesuai pilihan pemain.

## Tabel pemetaan waktu global di sumber

Semua detik di bawah mengacu ke video lengkap dan bersifat batas prototipe; untuk produksi kalibrasi tiap 1–3 frame perlu dilakukan.

| Area | Perkiraan interval | Isi visual asli | Interaksi game |
|---|---:|---|---|
| Perkenalan | 00:00–00:08 | Dua karakter, panah kanan | Tunggu panah terlihat, tekan panah |
| Judul | 00:08–00:14 | Logo Petualangan Kampung Tahu, **MULAI** | Tekan MULAI |
| Tujuan belajar | 00:14–00:24 | Tujuan, panah hijau kanan | Tekan panah kanan |
| Peta konsep | 00:24–00:32 | Lima lokasi/misi | Putar lalu peta level |
| Peta awal | 00:32–00:40 | LV1 tersedia, LV2–5 terkunci, **MULAI PETUALANGAN** | Masuk LV1 |
| LV1 masuk kebun | 00:40–00:45 | **MASUK KE KEBUN** | Tekan tombol asli |
| LV1 animasi | 00:45–00:53,6 | Menanam dan memanen kedelai | Jalan otomatis sampai kuis; tidak ada tombol lanjut yang konsisten pada versi penuh |
| LV1 kuis | 00:53,6–00:58,5 | `Tahu terbuat dari apa?` A kedelai, B kacang, C pisang, **Lihat jawaban** | A benar, B/C salah |
| LV1 hasil | 00:58,5–01:06,4 | `HEBAT!` dan `Yah, Salah!`, masing-masing punya tombol asli | Hanya cabang yang sesuai ditampilkan; AMBIL BINTANG / COBA LAGI |
| Peta pasca-LV1 | 01:06,4–01:15,2 | LV2 terbuka dan peta bergerak fokus LV2 | Bisa menuju LV2, ulang LV1 |
| LV2 lokasi | 01:15,2–01:22,7 | Rumah Pembuat Tahu, **MASUK!** | Tekan MASUK |
| LV2 materi | 01:22,7–01:47,7 | Bahan dan alat serta animasi membuat tahu | Mainkan video, tekan **Lanjutkan** pada akhir |
| LV2 kuis | 01:47,7–01:57,7 | Enam kartu urutan pembuatan tahu | Pilih keenam langkah menurut urutan; hasil benar/salah |
| LV2 hasil | 01:57,7–02:03,7 | `HEBAT!` / `Yah, Salah!` | AMBIL BINTANG / COBA LAGI |
| Peta pasca-LV2 | 02:03,7–02:11,7 | LV3 terbuka | Masuk LV3 |
| LV3 visual | 02:11,7–02:28,4 | Dapur Tahu, kotak-kotak tahu, tombol **Lanjutkan** | Lanjut lalu tampilkan misi |
| LV3 misi | 02:28,4–02:34,3 | `Misi 3: Kemana Tahu ku??`, dua baki tahu | **Aturan mana yang benar belum eksplisit di MP4**. Pilihan kiri digunakan sementara |
| LV3 hasil | 02:34,3–02:38,9 | `HEBAT!` / `Yah, Salah!` | Cabang berdasarkan pilihan |
| Peta pasca-LV3 | 02:38,9–02:48,9 | LV4 terbuka | Masuk LV4 |
| LV4 pembuka | 02:48,9–02:58,9 | Warung Sehat, **MASUK WARUNG** kemudian **Lanjutkan** | Tombol berbeda muncul pada fase berbeda, masing-masing perlu jeda |
| LV4 kuis | 02:58,9–03:08,9 | Lima pilihan makanan, **Lihat Jawaban** | Pilih `Tahu isi` dan `Tahu Bakso`; centang pada `Gethuk` di video adalah ketidaksesuaian isi |
| LV4 hasil | 03:08,9–03:18,1 | `HEBAT!` / `Yah, Salah!` | Cabang berdasarkan pilihan |
| Peta pasca-LV4 | 03:18,1–03:28,1 | LV5 terbuka | Masuk LV5 |
| LV5 pengantar | 03:28,1–03:36,1 | Dua karakter serta ilustrasi olahan kedelai | Jalan otomatis ke kuis |
| LV5 kuis | 03:36,1–03:46,1 | Pilihan aneka makanan dan produk, **Lihat Jawaban** | Pilih produk berbasis kedelai, aturan penilaian **sementara** |
| LV5 hasil | 03:46,1–03:55,4 | `HEBAT!` / `Yah, Salah!` | Cabang berdasarkan pilihan |
| Ending | 03:55,4–04:03,37 | Logo, karakter, bintang-bintang, piala emas | Tampilkan setelah berhasil menyelesaikan LV5 |

## Aturan interaksi yang sudah dipasang

- **Area sentuh transparan** ditempatkan pada koordinat tombol/gambar bawaan video dengan sistem koordinat 1280 × 720 yang menyesuaikan ukuran layar.
- Adegan diputar dengan `from` → `to` kemudian **ditahan menggunakan frame asli** di `hold` sampai pemain menekan tombol; beberapa adegan informasi otomatis lanjut.
- **Satu kuis = satu hasil**. Video salah tidak otomatis muncul setelah benar atau sebaliknya.
- Setelah menekan **AMBIL BINTANG**, progres terbuka diperbarui (hingga Level 5) dan disimpan pada perangkat.
- **COBA LAGI** kembali ke kuis yang sama; tombol ikon rumah pada layar salah kembali ke peta.
- **Level 2**: urutan yang dipakai (nomor kartu baris kiri-ke-kanan) adalah `atas kiri → atas tengah → atas kanan → bawah tengah → bawah kiri → bawah kanan`. Ini mencocokkan isi enam kartu pada video.
- **Level 3**: menekan baki putih kiri dipetakan ke hasil benar. **Ini asumsi yang belum dapat diverifikasi dari instruksi video**.
- **Level 4**: bahan tahu = `Tahu isi` dan `Tahu Bakso`, bukan gethuk. Gambar sumber telanjur memberi gethuk centang hijau; tidak dihapus demi komitmen aset asli.
- **Level 5**: pilihan yang diperlakukan benar sementara = tempe/keripik tempe, kecap, tahu, tempe bungkus daun, susu kedelai. **Perlu konfirmasi apakah ini memang maksud asli misi**.

## Kendala yang tidak boleh ditutupi

1. MP4 adalah gambar/video jadi. Tidak ada lapisan tombol asli yang bisa diekspor; ketepatan hotspot ditentukan lewat analisis koordinat dan harus diuji pada HP.
2. Pemutaran satu MP4 besar dengan banyak proses `seek` memerlukan pengujian nyata. Browser desktop tidak membuktikan Android WebView lancar.
3. Level 2 tidak memiliki penomoran yang dinamis sebagai umpan balik klik. Prototipe hanya memperbesar sedikit potongan gambar kartu asli saat dipilih, tanpa menggambar angka atau ikon baru.
4. Kebenaran misi Level 3 dan Level 5 belum pasti berdasarkan MP4. **Jangan gunakan nilai Level 3/5 untuk penilaian hasil belajar sampai diverifikasi**.
5. Video Level 4 memiliki penanda yang bertentangan dengan materi (gethuk). Tidak mungkin menghilangkan tanda tersebut tanpa mengedit aset sumber, yang tidak diizinkan.
6. Level 1 sebelumnya berupa cuplikan terpisah memiliki tombol tertentu yang tidak tampil konsisten pada video lengkap. Prototipe mengikuti **MP4 lengkap** yang dipilih pengguna sebagai sumber final.

## Prioritas pengujian berikutnya

(1) putar dari intro sampai piala pada browser desktop; (2) uji tiap tombol, posisi hotspot, dan volume; (3) bangun APK debug di Android Studio; (4) tes minimal pada satu HP Android asli; (5) tetapkan kunci jawaban Level 3 & 5 dan kebijakan penanganan centang gethuk sebelum dinyatakan final.
