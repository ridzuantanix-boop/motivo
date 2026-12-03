# Sambungan dan suara, langkah demi langkah

Mula dengan [START_HERE](../START_HERE.md) dan minta agent membimbing anda. Anda tak perlu sambungkan semua provider.

| Laluan | Key dalam MOTIVO | Apa yang pengguna buat |
|---|---|---|
| Gambar/klip + suara sendiri | Tiada | Beri fail kepada agent |
| [SuaraBM](https://aistudio.google.com/apps/6f395941-9fa4-42ea-bc5b-bb90fe0de6c7?showPreview=true) — cadangan BM | Tiada | Agent buka browser; login Google jika diminta, pilih suara dan eksport audio |
| Google AI Studio manual | Tiada | Jana/download audio dalam browser, beri lokasinya |
| Google API automatik | `GEMINI_API_KEY` | Simpan key sendiri secara tempatan |
| Nexabot | `NEXABOT_API_KEY` | Simpan key sendiri; pastikan akses/kredit API |
| Tanpa suara | Tiada | Nyatakan video sengaja tanpa narasi |

## Watermark gambar dan video Nexabot

Sebelum digunakan (termasuk sebagai imej rujukan i2v), agent periksa aset dan gunakan tool cleanup tempatan jika ada watermark, dengan **Watermark Remover** Nexabot sebagai fallback. Fail asal disimpan di `public/assets/<projek>/raw/`; hasil bersih di `clean/`. Agent periksa watermark, artifak, durasi dan audio sebelum menggunakan hasil. Jika fail asal sudah bersih, tidak perlu job removal tambahan.

Kontrak API remover belum disahkan: agent semak dashboard/docs semasa, atau buka browser dan bimbing login serta langkah manual jika diperlukan. Jika removal gagal, aset tidak digunakan diam-diam. Kos removal mesti termasuk dalam bajet yang dipersetujui. [Aliran kerja agent](../.agents/skills/motivo/references/nexabot-watermark.md).

## SuaraBM — pilihan utama voiceover BM

Cakap: **“Guna SuaraBM untuk voiceover. Buka browser dan bimbing aku.”**

1. Agent sediakan skrip dan arahan gaya berasingan, kemudian buka [SuaraBM](https://aistudio.google.com/apps/6f395941-9fa4-42ea-bc5b-bb90fe0de6c7?showPreview=true).
2. Jika diminta login Google, anda login sendiri dalam browser. Agent sambung selepas akses tersedia.
3. Pilih suara/gaya yang tersedia, jana apabila penghasilan audio diminta, dengar hasil dan download. Jika agent tidak boleh mengawal browser, ia beri skrip siap untuk anda tampal.
4. Simpan audio dalam `public/assets/<projek>/` dan beri lokasi kepada agent untuk semakan format, durasi, sebutan dan timing video.

Tidak perlu key SuaraBM dalam `.env`. Akses, kuota dan pilihan suara perlu disemak dalam aplikasi; penjanaan langsung belum diuji. Jika aplikasi tidak dapat dibuka, agent tawarkan pilihan suara lain dahulu.

## Nexabot

**Diperlukan untuk jana klip video AI melalui Nexabot.** Belum ada akaun? [Daftar Nexabot — referral Pawarna](https://nexabot.id/r/1391875). Agent akan minta anda masukkan key secara tempatan, bukan dalam chat. Rancang 15 saat bagi setiap scene/permintaan klip; semak model dan kos sebenar sebelum submit. Bentangkan brief dan dapatkan persetujuan sebelum penghasilan.

1. Buka [API keys Nexabot](https://nexabot.id/api-keys) dan login sendiri. Salin key daripada akaun anda. Halaman mungkin perlu login sebelum kawalan key muncul.
2. Beritahu agent “Buka `.env` dan tunjuk baris Nexabot tanpa memaparkan key.” Tampal selepas `NEXABOT_API_KEY=` dan save. Alternatif: `npm run connect -- nexabot` dalam terminal anda sendiri untuk input tersembunyi.
3. Minta “semak sambungan sahaja”. Agent menggunakan `npm run provider:check -- nexabot`, bukan submit video.
4. Jika 401/403, semak key/akses akaun; jika 429, semak had. Jangan beli pelan hanya berdasarkan nama atau harga dalam starter lama. [Dokumentasi API terkini](https://nexabot.id/api-docs).

## Google AI Studio manual — tiada key dalam MOTIVO

1. Minta agent sediakan skrip dan arahan sebutan berasingan.
2. Buka [Generate speech](https://aistudio.google.com/generate-speech), login, pilih model TTS dan suara yang tersedia. Label UI mungkin berubah.
3. Letakkan skrip dalam ruang teks dan gaya suara dalam kawalan/arahan yang sesuai. Untuk BM: “Bahasa Melayu Malaysia, natural, jelas dan tenang.” Dengar hasil dahulu.
4. Gunakan kawalan download/export yang tersedia. Simpan ke folder `public/assets/<projek>/`, kemudian beritahu agent lokasi fail sebenar. Jangan tukar extension jika format asal berbeza.
5. Agent semak audio, durasi dan sarikata sebelum menyunting video. Cara ini memerlukan langkah browser daripada anda setiap kali; ia tidak menyambungkan API secara automatik.

## Google API automatik

1. Buka [AI Studio API keys](https://aistudio.google.com/apikey). Cipta/pilih key pada projek yang sesuai mengikut UI Google. Semak syarat akses, kuota dan billing akaun; MOTIVO tidak mengaktifkan billing.
2. Isi `GEMINI_API_KEY=` dalam `.env`, atau jalankan `npm run connect -- google` dalam terminal interaktif sendiri. Jangan tampal key dalam chat/command.
3. `npm run provider:check -- google` menyemak akses senarai model sahaja; kejayaan itu tidak menjamin kuota TTS.
4. Agent menulis skrip dalam fail dan menjalankan semakan tempatan `scripts/google_tts.py` dahulu. Audio hanya dijana jika `--generate` digunakan selepas anda memberi izin menghantar skrip dan menggunakan API.

Model dan suara boleh diubah dalam `.env` melalui `GEMINI_TTS_MODEL` dan `GEMINI_TTS_VOICE`. Default ialah `gemini-3.8-flash-tts` / `Kore` berdasarkan dokumen rasmi yang disemak pada 2026-11-27. Model, harga dan akses boleh berubah; ini bukan janji penjanaan percuma. [Google TTS](https://ai.google.dev/gemini-api/docs/speech-generation) · [Google API keys](https://ai.google.dev/gemini-api/docs/api-key)

## Semakan status

`npm run providers` hanya membaca konfigurasi tempatan. Ia tidak memaparkan key dan tidak menghubungi provider. Key “tersedia” belum bermaksud “sudah disahkan”.

Jika terminal tidak menemui `python`, minta agent semak Python 3.10+ dan gunakan `python3` mengikut persekitaran, atau terus gunakan laluan editor/manual. Masalah setup tidak patut memaksa anda membeli API.

## Local watermark cleanup

Tool tempatan kini tersedia: `python scripts/watermark_cleanup.py --help`. Agent pilih kawasan watermark daripada frame sebenar, hasilkan calon tanpa API/browser dan semak before/after. Ini interpolasi FFmpeg, bukan pemulihan AI; hasil mungkin lembut dan perlu semakan visual. [Panduan dan batasan](LOCAL_WATERMARK_CLEANUP.md). Nexabot remover kekal fallback, bukan satu-satunya laluan.
