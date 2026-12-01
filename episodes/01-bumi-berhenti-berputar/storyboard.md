# Storyboard — Episode 01
## Jika Bumi Berhenti Berputar

**Master:** 9:16 · 1080×1920 · 30 FPS · 50,952 detik audio · 1.529 frame render  
**Visual:** hybrid 2D+3D, cinematic cartoon-science  
**Status:** VOICEOVER LOCKED — 7 BEAT WORD-ALIGNED — KIT IMPLEMENTED / FULL MOTION RENDER PENDING GPU

> Timing scene berikut mengikuti jeda yang terdeteksi pada voiceover final. Batas scene diselaraskan ke awal kata pertama pada setiap beat menggunakan word timestamps dari MP3 final. Jangan mengubah kecepatan atau pitch voiceover demi mengejar durasi.

| Scene | Timecode | Beat / visual action | Camera & motion | Transition | On-screen text |
|---|---:|---|---|---|---|
| 01 | 00:00.00–00:05.04 | Bumi berotasi perlahan di ruang angkasa. Pada pertanyaan pembuka, gerak visual planet melambat drastis sementara atmosfer dan elemen sekitar memberi petunjuk momentum. | Slow push-in; planet dominan di tengah. Beri ruang visual pada jeda dramatis setelah pertanyaan. | Match cut menuju awan dan kota. | BUMI BERHENTI?! |
| 02 | 00:05.04–00:13.58 | Establishing shot kota dari ketinggian. Lapisan awan bergerak konsisten; garis visual tipis memperlihatkan arah rotasi dan gerak atmosfer. | Aerial tracking stabil, parallax antara gedung, awan, dan horizon. | Whip-pan terkontrol mengikuti arah gerak, bukan kamera bergetar acak. | Bukan Bumi saja yang bergerak |
| 03 | 00:13.58–00:22.14 | Close-up pepohonan, debu, dan benda ringan yang terdorong. Visualisasi panah momentum membantu menjelaskan bahwa atmosfer dan objek mempertahankan gerak. | Dolly lateral; slow-motion singkat pada partikel untuk memperjelas sebab-akibat. | Debu memenuhi frame lalu membuka scene berikutnya. | MOMENTUM |
| 04 | 00:22.14–00:29.94 | Laut lepas dan garis pantai. Massa air bergerak kuat menuju pesisir dalam visualisasi konseptual; jangan gambarkan satu tsunami seragam yang melanda seluruh planet. | Wide aerial lalu turun mendekati garis pantai; skala kota terlihat sebagai pembanding. | Match cut dari garis horizon laut ke lengkung Bumi. | Dampaknya berbeda di setiap wilayah |
| 05 | 00:29.94–00:37.86 | Siluet manusia berdiri di permukaan Bumi. Garis gravitasi tetap mengarah ke pusat planet; diagram sederhana membedakan gravitasi dari rotasi. | Medium shot, orbit kamera kecil dan stabil; overlay diagram muncul bersih. | Diagram mengecil menjadi globe. | GRAVITASI TETAP ADA |
| 06 | 00:37.86–00:45.68 | Bumi terlihat dari luar angkasa. Perubahan rotasi divisualisasikan melalui garis sumbu dan transisi pencahayaan; hindari klaim bahwa seluruh pola siang-malam langsung menjadi satu pola sederhana tanpa konteks. | Slow orbit kamera mengitari globe; animasi garis sumbu dan terminator siang-malam. | Dissolve lembut ke Bumi yang tenang. | Rotasi membentuk banyak dinamika |
| 07 | 00:45.68–00:50.952 | Bumi kembali tampak tenang dan indah. Kamera mendekat perlahan, memberi ruang untuk pertanyaan penutup dan identitas seri. | Slow push-in lalu hold pada pertanyaan penutup; jangan memotong akhir suara. | End card singkat / cut tepat di akhir audio. | Apa dampak paling mengerikan? |

## Arahan produksi per scene
- **Scene 01:** planet 3D dengan shader atmosfer lembut; rotasi harus terbaca jelas sebelum perubahan.
- **Scene 02:** kota 3D sederhana dengan awan/lapisan atmosfer 2D untuk kedalaman.
- **Scene 03:** objek dan partikel memiliki arah gerak konsisten; jangan menambahkan ledakan atau kehancuran tanpa alasan.
- **Scene 04:** bangun skala dan ancaman lewat komposisi, bukan gelombang fantasi yang tidak masuk akal.
- **Scene 05:** diagram gravitasi harus intuitif dan tidak menyiratkan gravitasi berasal dari rotasi.
- **Scene 06:** jelaskan rotasi sebagai salah satu penggerak pola planet; visual siang-malam harus konseptual dan tidak terlalu menyederhanakan.
- **Scene 07:** turunkan intensitas visual untuk memberi jeda emosional sebelum CTA.

## QC wajib
1. Durasi audio sumber 50,952 detik; render 1.529 frame pada 30 FPS (50,9667 detik). Tangani selisih sekitar 0,015 detik dengan padding audio atau trim output, bukan time-stretch.
2. Semua scene punya satu fokus visual utama.
3. Semua batas scene berasal dari word timestamps audio final; periksa ulang sinkronisasi visual pada preview.
4. Arah momentum konsisten antar-shot.
5. Tidak ada teks penting di area UI platform (safe area 9:16).
6. Hindari flicker, morphing objek, perubahan desain Bumi, dan gerak kamera tanpa motivasi.
7. Ilustrasi ilmiah diberi label visualisasi konseptual bila berpotensi disalahartikan sebagai rekaman faktual.
8. Voiceover tetap foreground; BGM ducking; SFX tidak menutupi kata-kata penting.

## Status implementasi render
- Story layer Animated Shorts Kit aktif; mesin asli Three.js/R3F/Remotion tidak diubah.
- TypeScript check, hard gates, dan camera-jitter check lulus. Tujuh representative still 540×960 berhasil dirender dan lolos pemeriksaan nonblank/kontras/variasi dasar.
- Full-duration preview belum selesai: cloud software renderer baru mencapai 14/1.529 frame dalam sekitar 75 detik. Proses dihentikan aman karena batas pekerjaan cloud 15 menit dan estimasi render terlalu panjang.
- Belum ada MP4 preview atau Full HD final. Workflow GitHub Actions disiapkan manual-only untuk dijalankan pada runner/workstation yang memadai.
- Audio render direncanakan voiceover-only; BGM dan SFX tetap nonaktif sampai ketersediaan serta lisensi komersialnya terverifikasi.
