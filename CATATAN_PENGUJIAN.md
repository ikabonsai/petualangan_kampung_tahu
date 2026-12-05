# Catatan pengujian — 15 Oktober 2026

**Berhasil (logic-only Chromium/Playwright, kondisi video dijeda secara simulatif):**
- Level 1: A → benar, B → salah, COBA LAGI → kuis, AMBIL BINTANG → peta.
- Level 2: enam kartu urutan yang diharapkan → benar; urutan berbeda → salah.
- Level 3: memilih baki kiri → benar (berdasarkan aturan sementara).
- Level 4: tahu isi + tahu bakso → benar; gethuk → salah.
- Level 5: pilihan sementara → benar; hasil benar Level 5 → ending.
- Tidak ditemukan exception JavaScript pada rangkaian tes logika simulatif.

**Belum diuji / bukan klaim lulus:**
- Kompilasi APK (tidak tersedia Android SDK/Gradle dalam lingkungan pengembangan).
- Runtime Android WebView dan codec/seek video MP4 lokal pada ponsel sesungguhnya.
- Keharmonisan audio/narasi setelah lompatan waktu scene.
- Ketepatan hotspot pada resolusi dan aspect ratio berbeda.
- Validasi konten kuis Level 3 dan 5 serta tanda centang gethuk pada Level 4.

**Instruksi QA manual:**
- Selalu uji `MASUK`, `Lanjutkan`, panah, jawaban, `Lihat Jawaban`, `AMBIL BINTANG`, `COBA LAGI`, tombol rumah jika terlihat, dan peta level terkunci.
- Tonton video satu kali dari awal sampai akhir setelah seluruh kuis dijawab benar untuk mendeteksi blink/fragmen scene yang tersisa.
- Ulangi dengan jawaban salah di setiap level; verifikasi video hasil benar tidak otomatis muncul.
- Tutup dan jalankan ulang game, lalu pastikan progres tersimpan dan level terkunci tidak dapat dipilih.
