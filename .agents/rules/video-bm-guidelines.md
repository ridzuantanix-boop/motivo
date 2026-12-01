---
trigger: always_on
---

# Peraturan Wajib Penghasilan Video Bahasa Melayu

Baca `.agents/skills/motivo/references/production-brief.md`: gunakan BM Malaysia natural, bentangkan brief lengkap dan tunggu persetujuan sebelum penghasilan. Perancangan klip Nexabot ialah 15 saat per scene.

1. **Bahasa Melayu Sepenuhnya:** Semua skrip dialog, suara latar, sarikata, tajuk babak, dan kad info wajib dalam Bahasa Melayu yang natural (elak bahasa Inggeris kecuali kata nama khas seperti `UNESCO` atau `SkyBridge`).
2. **Audio Mengikut Jenis Video:**
   - **Video berdialog / ada watak bercakap (*host*, *tour guide*, *review*):** Masukkan baris dialog Bahasa Melayu terus ke dalam *prompt* video Nexabot (`i2v` atau `t2v`). Kekalkan trek audio asal Nexabot (`unmuted` dalam Remotion, `playbackRate: 1.0`) supaya *lip-sync* dan suara sepadan.
   - **Video naratif negeri / dokumentari *faceless* tanpa dialog *on-cam*:** Cadangkan SuaraBM dahulu (baca `.agents/skills/motivo/references/suarabm.md`), atau guna rakaman pengguna, Google AI Studio manual, Google API melalui `scripts/google_tts.py`, suara Nexabot, atau SuaraKita jika pengguna bekalkan akses. Ikut pilihan pengguna dan panduan provider; jangan wajibkan API. Setting/endpoint Nexabot lama perlu disemak dengan dokumentasi semasa. Jangan guna `edge-tts` sebagai pengganti senyap kepada suara natural yang dipilih.
3. **Kepatuhan Tutup Aurat:** Semua individu dalam latar belakang atau subjek video wajib berpakaian sopan dan menutup aurat (wanita bertudung serta berbaju lengan panjang & seluar/kain labuh; lelaki berbaju & berseluar panjang; tiada pakaian mendedahkan aurat atau pakaian renang).
4. **Kawal Kos & Kualiti Klip:** Semak *contact sheet* frame dengan `ffmpeg` sebelum merender. Jika hanya 1 sub-babak rosak atau *morph*, rancang klip ganti 15 saat dan gunakan bahagian yang diperlukan (jangan andaikan klip pendek lebih murah) dan cantumkan dengan `ffmpeg`.
5. **Persekitaran Windows PowerShell:** Sentiasa guna `npm.cmd` dan `npx.cmd` (elak `npm.ps1`), dan jangan guna operator `&&` dalam PowerShell; guna `; if ($LASTEXITCODE -ne 0) { ... }`.
