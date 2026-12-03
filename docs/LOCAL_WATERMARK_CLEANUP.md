# Buang watermark secara tempatan

MOTIVO kini ada tool percubaan tanpa browser, login, API atau kredit tambahan. Ia menggunakan **FFmpeg delogo**, iaitu interpolasi piksel dari sekeliling kawasan yang dipilih. Ia bukan AI inpainting atau reverse-alpha restoration, dan tidak mengesan watermark secara automatik. Ia boleh melembutkan tekstur atau meninggalkan kesan pada latar yang rumit.

Prasyarat: Python 3.10+, FFmpeg (dengan filter `delogo` dan encoder `libx264`) dan FFprobe. Tiada pakej Python tambahan. Guna hanya pada aset projek yang dibenarkan; kekalkan rekod sumber AI.

1. Agent periksa frame saiz sebenar untuk menentukan kawasan watermark. `--region` ialah `x,y,width,height` dalam piksel sumber, bukan saiz paparan preview. Jangan guna koordinat contoh pada semua video.
2. Jalankan dry-run; ia membaca metadata sahaja dan tidak menulis hasil:

```sh
python scripts/watermark_cleanup.py --input public/assets/projek/raw/scene.mp4 --output public/assets/projek/clean/candidate.mp4 --region 855,1678,90,110
```

3. Tambah `--apply` untuk menghasilkan calon video dan folder `candidate.mp4.review/`. Original tidak ditimpa; output sedia ada ditolak. Video mengekalkan dimensi/fps dan audio asal melalui stream copy. Tool membandingkan hash bitstream audio dan durasi sebelum menerima calon. MP4 dengan audio yang tidak serasi akan gagal; tiada pertukaran senyap kepada audio baharu.
4. Periksa frame before/after pada awal, pertengahan dan akhir, serta keseluruhan gerakan di kawasan watermark. `report.json` sentiasa melabel hasil `candidate-needs-visual-review`; kejayaan teknikal bukan kelulusan visual. Catat pass/fail dalam review projek sebelum komposisi menggunakan fail itu. Jika ada smear, flicker atau butiran rosak, jangan anggap ia bersih.

Untuk gambar tunggal, guna `--image` dan output `.png`. Animasi/multi-page bukan laluan gambar tunggal ini.

Contoh koordinat di atas berdasarkan **klip ujian Nexauto Pilot 1080×1920**, bukan preset universal Gemini/Veo. Watermark lain atau kedudukan berubah memerlukan pemeriksaan semula. Tool ini tidak menggantikan piksel asal secara tepat; matlamat versi pertama ialah calon yang boleh dibandingkan.

Jika hasil tempatan tidak sesuai, [Nexabot Watermark Remover](https://nexabot.id/watermark-remover) ialah fallback browser percuma tanpa login. Percubaan 15s dan 7.5s dalam browser dalaman pada 2026-12-02 tidak mengeluarkan hasil dalam tempoh ujian. Dokumentasi API awam ialah [Developers](https://nexabot.id/developers); jangan andaikan `watermark:false` bermakna fail sebenar pasti bersih.
