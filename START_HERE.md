# Baru install? Cakap ini kepada agent.

> **Buka MOTIVO dan bimbing aku buat video pertama. Aku baru mula.**

Agent patut membimbing anda satu langkah pada satu masa: pilih video, bahan visual dan suara. Anda tak perlu hafal arahan terminal, nama model atau format API.

**Semua jenis guna gaya clean:** visual jadi fokus; tiada label kecil di penjuru, watermark atau overlay melekat secara automatik. Teks muncul hanya bila membantu cerita, dengan saiz jelas dan masa masuk/keluar. Sarikata, lirik atau label diagram yang diperlukan tetap boleh digunakan. [Lihat panduan clean](docs/CLEAN_STYLE.md).

Agent juga patut tunjuk senarai jenis video: **faceless, affiliate, drama pendek/sketsa, dokumentari, host review, tutorial, Top 5/perbandingan, promo, lagu/lirik, travel, podcast dan motion graphics**. Pilih nombor atau terus bagi idea. [Lihat katalog dan bahan yang diperlukan](docs/VIDEO_TYPES.md).

## Nexabot API untuk jana video AI

**MOTIVO menggunakan Nexabot API untuk menjana klip video AI.** Agent akan minta anda masukkan key Nexabot secara tempatan. Belum ada akaun? [Daftar Nexabot di sini — referral Pawarna](https://nexabot.id/r/1391875), kemudian buka [API keys](https://nexabot.id/api-keys). Isi `NEXABOT_API_KEY=` dalam `.env` atau jalankan `npm run connect -- nexabot` di terminal sendiri. Jangan tampal key dalam chat. SuaraBM ialah pilihan suara berasingan.

Cadangan video Nexabot menggunakan **15 saat setiap scene**: 30 saat = 2 scene, 45 saat = 3, 60 saat = 4. Beberapa shot boleh disunting dalam satu scene. Ini dasar jimat kredit berdasarkan kos sama bagi pilihan durasi yang dimaklumkan pemilik projek; agent semak kos/model semasa sebelum submit. Bahan sendiri dan motion graphics tempatan masih boleh tanpa Nexabot.

Sebelum bina video, agent bentangkan **hook, skrip mengikut babak, shotlist, audio, aset dan andaian kreatif** untuk anda semak. Selepas brief dipersetujui, barulah penghasilan bermula; hasil render diperiksa dari segi visual, timing, audio dan kesinambungan. Semua skrip/dialog menggunakan BM Malaysia natural, tanpa dakwaan produk, harga atau testimoni yang tidak diberi.

**Aset Nexabot:** agent periksa gambar/video, gunakan tool cleanup tempatan jika berwatermark (Watermark Remover Nexabot sebagai fallback), kemudian periksa hasil sebelum digunakan. Fail asal disimpan berasingan; komposisi menggunakan fail bersih. Jika remover perlu login atau langkah manual, agent bimbing anda. Kos removal dikira dalam bajet; integrasi API remover belum disahkan.

## Pilih melalui rupa

[![12 contoh jenis video MOTIVO](docs/gallery/overview.jpg)](docs/STYLE_GALLERY.md)

Klik [galeri contoh adegan](docs/STYLE_GALLERY.md): drama ada watak berlakon, review ada presenter dan produk, podcast ada pembicara/mikrofon. Setiap contoh menerangkan rupa serta isi video. Gambar dijana AI untuk penerangan, bukan klip siap. Cakap: **“Aku nak drama keluarga macam nombor 3.”** Cerita dan gaya boleh diubah.

| Nak buat apa? | Cakap kepada agent |
|---|---|
| Faceless | “Aku nak video fakta 30 saat. Tolong cadangkan topik dan gaya.” |
| Affiliate | “Aku ada gambar produk. Bantu tulis skrip dan susun video 9:16.” |
| Drama pendek | “Bantu buat sketsa komedi dua watak, 45 saat. Cadangkan skrip dan laluan produksi dulu.” |
| Senarai pilihan | “Tunjukkan semua jenis video yang MOTIVO boleh bantu buat, termasuk bahan yang diperlukan.” |
| Sambung Nexabot | “Bimbing aku sambung Nexabot. Tunjuk tempat isi key secara tempatan.” |
| SuaraBM (cadangan BM) | “Guna SuaraBM untuk voiceover. Buka browser dan bimbing aku login jika perlu.” |
| Suara Google tanpa API | “Sediakan skrip dan bimbing aku guna Google AI Studio manual.” |
| Suara Google automatik | “Bimbing aku sambung Google API untuk narasi. Jangan jana audio dulu.” |
| Guna bahan sendiri | “Aku nak guna gambar dan rakaman suara sendiri, tanpa API.” |

## Pilihan suara paling mudah

**Ada rakaman?** Berikan lokasinya kepada agent.

**Nak voiceover BM?** Pilih [SuaraBM](https://aistudio.google.com/apps/6f395941-9fa4-42ea-bc5b-bb90fe0de6c7?showPreview=true). Agent sediakan skrip dan buka browser. Login Google sendiri jika diminta, kemudian agent bantu pilih suara yang tersedia dan eksport audio. Tidak perlu key dalam MOTIVO. Jika browser tidak boleh dikawal, agent beri langkah manual.

**Nak suara AI, belum ada key?** Agent sediakan skrip. Buka [Google AI Studio — Generate speech](https://aistudio.google.com/generate-speech), jana/dengar audio melalui akaun sendiri, kemudian download. Beritahu agent tempat fail disimpan. Cara manual ini tidak memerlukan key Google dalam MOTIVO; akses dan had tertakluk kepada Google.

**Nak automatik dari agent?** Gunakan key Google API sendiri. Agent akan bimbing mendapatkan key melalui [AI Studio API keys](https://aistudio.google.com/apikey) dan menyimpannya secara tempatan. Penggunaan API mungkin melibatkan kuota atau bayaran.

## Di mana nak isi key?

Key Nexabot dan Google ialah dua key berasingan. Login Antigravity bukan API key kedua-duanya.

Cara melalui editor: minta agent buka `.env`, kemudian tampal key selepas `=` pada baris provider yang dipilih. Jangan kongsi key dalam chat atau issue GitHub. Isi yang diperlukan sahaja:

```env
NEXABOT_API_KEY=
GEMINI_API_KEY=
```

Cara input tersembunyi: jalankan `npm run connect -- nexabot` atau `npm run connect -- google` dalam terminal interaktif anda sendiri (Windows: `npm.cmd`). Key tidak dipaparkan. Perlu Python 3.10+; jika tiada, guna editor.

Menyimpan key tidak menjana video/audio. Minta “semak sambungan sahaja” untuk semakan baca sahaja. Beritahu idea video bila anda sedia. [Panduan provider](docs/PROVIDERS.md)

## Local watermark cleanup

Tool tempatan kini tersedia: `python scripts/watermark_cleanup.py --help`. Agent pilih kawasan watermark daripada frame sebenar, hasilkan calon tanpa API/browser dan semak before/after. Ini interpolasi FFmpeg, bukan pemulihan AI; hasil mungkin lembut dan perlu semakan visual. [Panduan dan batasan](docs/LOCAL_WATERMARK_CLEANUP.md). Nexabot remover kekal fallback, bukan satu-satunya laluan.
