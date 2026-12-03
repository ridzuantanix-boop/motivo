# Brief, bahasa dan perancangan Nexabot

## Arahan produksi

Semua skrip dan dialog mesti dalam Bahasa Melayu Malaysia yang natural, seperti orang Malaysia betul-betul bercakap. Elakkan ayat formal, terjemahan terus daripada bahasa Inggeris, frasa iklan klise dan penerangan yang terlalu panjang. Jangan tambah dakwaan produk, harga atau testimoni yang saya tidak beri.

Sebelum bina video, bentangkan hook, skrip mengikut babak, shotlist, audio dan aset yang diperlukan. Jika ada keputusan kreatif besar yang belum jelas, nyatakan andaian supaya saya boleh semak. Selepas brief dipersetujui, baru hasilkan video dan periksa hasil render, termasuk visual, timing, audio dan kesinambungan.

## Sambungan dan bajet

- Laluan utama penjanaan klip AI MOTIVO menggunakan **Nexabot API**. Semak status key tanpa memaparkannya. Jika belum tersedia, minta pengguna memasukkan `NEXABOT_API_KEY` melalui editor `.env` atau `npm run connect -- nexabot` dalam terminal interaktif mereka sendiri. Jangan minta key dalam chat.
- Belum ada akaun? Beri [pautan daftar Nexabot — referral Pawarna](https://nexabot.id/r/1391875), kemudian [halaman API keys](https://nexabot.id/api-keys). Login agent atau SuaraBM tidak membekalkan key Nexabot.
- Cadangkan **15 saat bagi setiap scene/permintaan klip Nexabot**: 15s = 1 scene, 30s = 2, 45s = 3, 60s = 4. Satu scene boleh mengandungi beberapa shot atau potongan suntingan; jangan jadikan setiap shot pendek permintaan berbayar baharu.
- Dasar jimat kredit ini berdasarkan maklumat pemilik projek bahawa kos sama untuk setiap pilihan durasi. Semak durasi/model dan kos sebenar dalam dashboard/dokumentasi akaun sebelum submit; jangan reka angka kredit atau menjamin harga kekal. Jika model yang tersedia tidak menyokong 15 saat atau kos berbeza, jelaskan dan semak semula pelan dengan pengguna.
- Untuk durasi akhir bukan gandaan 15, cadangkan bilangan klip minimum (`ceil(durasi / 15)`) dan tunjuk bahagian yang akan dipotong. Contoh 40s: 3 klip 15s, gunakan 40s dalam edit. Jangan panjangkan brief tanpa persetujuan.
- Untuk kecacatan klip, cuba trim, cutaway atau aset sedia ada dahulu. Jika perlu jana semula, rancang klip ganti 15 saat dengan kesinambungan yang diperlukan dan gunakan bahagian terbaik; elakkan cadangan regen 5–6 saat atas andaian ia lebih murah. Kekal dalam bajet yang dipersetujui.
- Audio TTS dan muzik mempunyai durasi sendiri; dasar klip 15 saat tidak memotong narasi/lagu secara paksa. Bahan sendiri dan motion graphics tempatan tidak memerlukan Nexabot API.

## Aset Nexabot mesti bersih sebelum digunakan

Ikut [nexabot-watermark.md](nexabot-watermark.md) bagi gambar dan video, termasuk imej input i2v. Simpan fail asal, gunakan calon cleanup tempatan jika ada watermark (remover Nexabot sebagai fallback), periksa hasil dan gunakan fail bersih sahaja. Masukkan kos tambahan dalam bajet brief; jangan andaikan penjanaan klip sudah merangkumi removal.

## Bentangkan sebelum penghasilan

Tunjuk satu brief ringkas yang boleh disemak: hook; jadual scene dengan masa, skrip/dialog, shotlist dan teks skrin (atau `none`); pelan audio; aset tersedia/perlu dijana; andaian kreatif; bilangan klip 15 saat dan anggaran kredit jika boleh disahkan. Dapatkan persetujuan pada brief ini sebelum jana aset atau bina/render video. Persetujuan brief yang jelas dalam sesi kekal terpakai; jangan minta semula jika tiada perubahan besar. Setup dan persediaan brief boleh diteruskan tanpa penjanaan.

Selepas render, periksa fail sebenar: visual dan teks, timing/potongan, audio/sebutan/lip-sync serta kesinambungan watak, pakaian, produk dan lokasi. Nyatakan jika semakan hanya frame statik atau audio tidak dapat didengar; jangan dakwa keseluruhan render sudah ditonton jika belum.

Local watermark cleanup: follow `.agents/skills/motivo/references/nexabot-watermark.md` and `docs/LOCAL_WATERMARK_CLEANUP.md`. The FFmpeg tool requires an inspected region and visual approval of its candidate; no browser login or API credits are needed.
