# Kamera, ruang dan cahaya untuk animasi GT

Studi tujuh file lokal Daren, 18 Desember 2026. Pakai panduan ini saat merencanakan kamera, pencahayaan, editing, atau memeriksa hasil akhir. Utamakan brief terbaru. Rujukan di bawah menjelaskan gambar yang terlihat. Nilai percobaan GT adalah rancangan kita sendiri.

## Sebelum bikin keyframe

Tulis satu kalimat per shot. Contoh, “Mata tetap di kanan, cahaya masuk dari kanan atas, rambut tertinggal ke kiri, potong setelah tatapan terbaca.” Tentukan titik perhatian, pemicu gerak, bagian yang bergerak paling cepat dan momen berhenti. Tonton potongan satu shot sebelum dan sesudahnya.

1. **Framing.** Letakkan mata, tangan atau tujuan aksi di posisi yang jelas. Cek siluet ukuran kecil. Pertahankan arah pandang, garis lantai, dan ruang ke arah gerak. Saat cut ke ukuran baru, cek mata penonton mendarat di mana.
2. **Gerak utama.** Animasi subjek dulu, kemudian pilih satu gerak kamera. Coba tahan, ikuti sedikit terlambat, lalu susul dengan percepatan searah. Letakkan puncak kecepatan di perjalanan. Rem sebelum pose atau reaksi yang perlu dibaca. Untuk peralihan yang berlanjut melewati cut, pertahankan arah dan sebagian kecepatan.
3. **Kamera genggam.** Mulai dengan pergelangan dimatikan. Bila perlu, tambahkan drift panjang dan satu koreksi lembut terhadap posisi subjek. Untuk kontinuitas, fase boleh berjalan saat amplitudo nol. Cek apakah detail mata malah mondar-mandir. Pisahkan gerakan bahu, koreksi pendek, dan impuls kontak. Beri jeda di antaranya. Hindari menumpuk roll, zoom dan guncangan.
4. **Kedalaman.** Pilih objek statis dekat, dua penanda jauh, dan bidang tokoh. Rancang apa yang tertutup dan apa yang terungkap. Cek dengan partikel, rambut, flare, dan motion blur dimatikan. Lihat uji kota di bawah.
5. **Cahaya.** Tetapkan sumber, bidang yang diterangi, penghalang dan daerah gelap yang dipertahankan. Cek nilai gelap-terang sebelum bloom. Bayang poni bergerak bersama kepala. Rim terputus di bagian tertutup. Tempatkan pantulan lantai pada sisi bawah dan jaga bayangan kontak menempel. Pergerakan highlight mengikuti sumber relatif terhadap objek.
6. **Evaluasi.** Tonton normal tanpa suara, kemudian dengan musik dan SFX. Periksa tiga frame sebelum, tepat pada dan tiga sesudah kontak. Bandingkan uji kamera dasar dengan versi ditambah gerak sekunder. Jika perhatian terpecah, hilangkan lapisan yang bersaing terlebih dahulu.

## Yang berubah setelah melihat footage lokal

Kajian awal mengandalkan beberapa cuplikan dan mengecek tambahan offset kamera Depth. Sekarang nilai jalur titik perhatian **di hasil komposit**. Gerakan lensa, tubuh, ekspresi, geometri dan efek sama-sama bisa menggeser titik itu. Pengaturan lama di Depth berguna untuk pengujian. Tentukan amplitudo genggam dari kebutuhan tiap shot.

### Blue Archive • 3rd Anniversary dan After the Bell

Sumber [Blue Archive](https://www.youtube.com/watch?v=U48UfLRh6XM&t=50s) 00:50–01:24 dibandingkan dengan GT Depth 18 fps 00:00–00:34. Gambar dan subjek berbeda. Kolom angka adalah median perpindahan pusat gambar dari model gerak dominan per 1/6 detik, dalam persen lebar. Angka dalam kurung menunjukkan jumlah jendela yang lolos dibanding total.

| Sumber / waktu GT | Sumber | GT | Keputusan produksi |
| --- | ---: | ---: | --- |
| Album 01:04,60–01:07,10 / 14,60–17,10 dtk | 0,094% (50/70) | 0,349% (34/42) | Biarkan foto tetap terbaca. Coba perubahan fokus singkat di atas framing tenang. |
| Mata dan lanskap 01:08,50–01:12 / 18,50–22 dtk | 0,071% (74/100) | 0,413% (54/60) | Pindahkan perhatian lewat pantulan di iris, perubahan ukuran saat cut dan cahaya balik. |
| Grup 01:12–01:14,70 / 22–24,70 dtk | 0,304% (26/76) | 0,405% (34/46) | Banyak cut dan kilat. Percayakan timing pada inspeksi siluet per frame, data gerak hanya sebagian. |
| Bukit 01:16–01:18,40 / 26–28,40 dtk | 0,382% (66/67) | 0,315% (40/41) | Pertahankan perjalanan wide. Cek figur, lereng dan meteor secara terpisah. |
| Potret 01:18,50–01:20,85 / 28,50–30,85 dtk | 0,062% (66/66) | 0,267% (40/40) | Turunkan koreksi bolak-balik. Biarkan rambut dan pantulan membawa sisa energi. |
| Seluruh 34 detik | 0,130% (509/1015) | 0,419% (392/609) | Hindari satu pengali shake untuk seluruh MV. |

**Uji mata selama dua detik.** Mulai f2360 sumber dan f516 GT pada 01:18,667 dan 00:28,667. Pakai 13 titik setiap 1/6 detik. Semua sampel melewati korelasi 0,73. Perkiraan lintasan pada lebar 1920 px.

| Hasil | Panjang jalur | Jarak awal–akhir | Jarak / jalur |
| --- | ---: | ---: | ---: |
| Sumber | 35,7 px | 31,9 px | 0,89 |
| GT Depth | 57,4 px | 10,8 px | 0,19 |

Rasio mendekati satu berarti jalur relatif langsung. Berlaku untuk potret yang dimaksudkan mengalir searah. Gerakan balik karena reaksi atau getaran kontak bisa memerlukan rasio rendah. Hindari rasio pada titik yang nyaris diam. Cek kedua mata dan pangkal hidung ketika kedip atau cahaya mengganggu tracking.

**Percobaan khusus potret ini.** Pada rig Depth, titik tetap (825,281) di bidang d=1 menempuh 56,7 px dengan handheld dan 3,4 px tanpa handheld di sampel yang sama. Mematikan getaran saja bisa membuat shot mati. Coba gerak layar ke kiri 26 px dan naik 15 px dalam dua detik dengan u²(3−2u) serta 15% amplitudo offset lama, tanpa impuls baru. Simulasi titik memperkirakan panjang 35,5 px dan jarak 31,6 px. Ini eksperimen matematis di layar 1080p, belum diuji sebagai render. Gunakan arah yang sesuai komposisi. Bangun dalam kurva utama dan lunakkan perubahan amplitudo di batas shot.

**Batas estimasi.** Di bukit GT, estimasi rotasi pola gambar terakumulasi sekitar 5°, sementara perubahan sudut rig sebenarnya sekitar 0,36° antara f468 dan f510. Gerak lapisan bisa mendominasi hasil pelacakan. Jangan menyimpulkan sudut kamera, lensa atau preset dari optical flow.

## Tujuh sumber dan latihan praktis

### 1. [Sakamoto Days • Setsunarensa](https://www.youtube.com/watch?v=IBbiohFlW0s&t=206s) — kedalaman dan rem

- 02:08,20–02:08,80. Profil di kanan hampir menetap. Tiang dan kabel bergeser ke kiri, rambut dan pantulan berpindah sendiri. Lalu burung dan figur kecil mengubah skala. Latih kamera mengikuti wajah melintasi tiang dengan celah untuk arah pandang.
- 02:52,20–02:55,07. Lengan dan rantai menjadi diagonal gelap di latar putih. Ada jeda yang terbaca di tengah sapuan cepat. Uji pose tajam, sapuan singkat, dan pemulihan siluet.
- **03:26,80–03:27,90, f6204–6237.** Tampilan kota melebar. Pada gambar 1920 px, pusat potongan gedung dekat kanan bergeser sekitar (−172,+19) px, jauh kanan (−26,−21), jauh kiri (+29,−28). Selaraskan dua titik jauh dengan translasi, rotasi dan skala seragam. Sisa gerak gedung dekat sekitar (−135,+45) px. Satu zoom global tidak bisa menyelaraskan ketiganya. Ini bukti perbedaan gerak bidang di layar. Kedalaman fisik dan teknik editor belum diketahui.

**Latihan GT.** Mulai dengan kartu sprite datar di depan, tengah dan jauh. Tambahkan bidang atmosfer bila perlu. Proyeksi lubang jarum dengan sumbu layar Y ke bawah mengikuti x = cx + f(X−Cx)/(Z−Cz) dan rumus setara untuk y. Saat kamera bergeser ΔX sambil mempertahankan bidang Zs, pergeseran relatif horizontal adalah −f ΔX (1/Z − 1/Zs) untuk translasi murni dan lensa tetap. Contoh f = 900 px, ΔX = 0,08, Z = 0,5 / 1 / 3 dan Zs = 1 menghasilkan −72 / 0 / +48 px. Ini contoh geometri. Tuning ditentukan ruang dan occlusion. Untuk kamera maju atau mundur, perbarui penyebut pada setiap bidang. Sisakan gambar di luar tepi untuk bagian yang terungkap. Pada rig Depth, d = 1/Z dan d = 0 khusus overlay. Tempatkan kaki, pijakan dan bayangan kontak pada proyeksi sama.

### 2. [After God • Licht und Schatten](https://www.youtube.com/watch?v=4_b3j4nm4kQ&t=14s) — koreksi tangan

- 00:14,50–00:15,77. Ikon baterai di kanan atas tetap di tempat saat bangunan dan subjek bergeser terhadap bidikan. Ketajaman turun lalu kembali. Pertahankan overlay di ruang layar. Gerakkan framing dunia mengikuti kesalahan posisi subjek dengan jeda dan redaman. Jangan menambah tanda bidik ke MV bila cerita tidak memintanya.
- 00:53,80–00:55,53. Bahu kanan yang besar membingkai figur kecil di kiri dengan sumber terang di belakang. Coba tutup sisi layar dengan bahu gelap dan cek siluet jauh sebelum menambah flare.

### 3. [My Broken Mariko • Sparkle](https://www.youtube.com/watch?v=PTOVJDZpsRU&t=15s) — POV dan gerak mandiri

- 00:15,30–00:16,80. Tangan menyapu dekat lensa, bentuk telapak terbaca sekitar 16,23–16,52 lalu gambar memutih. Beri tangan lintasan, perubahan ukuran dan blur lokal. Pertahankan orientasi ruang sampai pose dikenali.
- 00:19,90–00:21,03. Pergeseran horizontal fitur mata sekitar +28 px dan tepi gelembung besar +285 px pada 1080p. Air bergerak sendiri. Jangan mengubah selisih ini menjadi rasio kedalaman kamera.

### 4. [Blue Archive • 3rd Anniversary](https://www.youtube.com/watch?v=U48UfLRh6XM&t=65s) — ritme dan fokus

- 01:05,73–01:06,90. Detail album melembut, tajam, melembut dan kembali tajam. Coba satu pencarian fokus sambil menahan sudut kamera.
- 01:12,50 / 12,83 / 13,10 / 13,37 / 13,70 / 14,10. Area sangat terang berturut-turut sekitar 0,2 / 64,7 / 27,4 / 50,7 / 13,5 / 66,3 persen. Selang gelap memperjelas kemunculan kelompok berikut. Coba bukaan cahaya setempat dan potong ke siluet jelas. Hindari rentetan flash penuh.
- 01:16,40–01:18,33. Bandingkan posisi awal dan akhir meteor (−98,+124 px) dengan badan (−33,−1 px). Flare menutupi sebagian figur di tengah. Sesudah cut, jaga garis mata, teruskan arah gerak pada ujung rambut dan cahaya.
- f2357–2417. Dari 60 selisih berurutan, 30 nyaris diam secara berselang-seling di file 30 fps. Bisa berasal dari timing animasi atau konversi. Untuk GT 18 fps, susun durasi dalam detik lalu pilih pose yang sengaja ditahan. Menggandakan setiap frame di 18 fps hanya memberi 9 perubahan per detik.

### 5. [Blue Lock • Episode Nagi](https://www.youtube.com/watch?v=uzEuUl5VVaM&t=31s) — kecepatan relatif

- 00:31–00:34. Badan terbaca di tengah, garis dan cahaya di belakang bahu membawa laju. Coba kamera mengikuti dada dan gerakkan marka lapangan di bidang tanah.
- 00:45,55–00:46,46. Pemain besar terpotong di kiri dan figur kecil berlari ke cahaya sian di kanan. Pisahkan kurva bola, pelari dan framing. Tahan titik tujuan agar arah terbaca sebelum sorot melebar.

### 6. [Jujutsu Kaisen • Imaginary Reload](https://www.youtube.com/watch?v=c3qKzMkj2IM&t=17s) — benturan singkat

- f522, f523–529, f530–532, lalu f533. Panel merah, perubahan tajam figur terhadap latar, sapuan searah, lalu gambar kembali terbaca. Tujuh frame pada 30 fps sekitar 0,23 detik atau empat frame di 18 fps. Coba satu perubahan kontras lokal, pose kontak jelas, satu dorongan searah gaya lalu tahan reaksinya. Hindari rentetan inversi terang-gelap.

### 7. [Gokurakugai • Scar](https://www.youtube.com/watch?v=zi7tgDFrMv8&t=72s) — cahaya sebagai aksi

- 01:12,90–01:14,10. Sumber muncul di bukaan kanan bawah. Pada empat sampel berselang 0,4 detik, luma rata-rata area bukaan naik 127 → 177 → 204 → 219 dan area dinding 11 → 25 → 42 → 56. Rata-rata RGB dinding bergeser dari (4,12,22) ke (84,48,58). Tepi kiri tetap hitam. Hanya 1,94% seluruh gambar melewati ambang terang di akhir. Cut ke wajah terang terjadi di sekitar 01:14,23.
- Uji sumber kecil di belakang kusen, masking pada dinding yang menghadap sumber, pantulan lebih lemah di sisi lain dan bloom terakhir. Lihat apakah arah cahaya masih jelas tanpa flare. Cek terpisah nilai sumber, penerima, bayangan dan mata.

## Cara mengukur ulang

- Tujuh sumber 1080p, 19.369 frame, durasi total 10:58,93. Blue Lock 23,976 fps, lainnya 30 fps. Nomor frame berbasis nol. Gunakan 18 fps untuk After the Bell dan MV sejenis, 24 fps untuk animasi lain kecuali brief menentukan lain.
- Ukur perpindahan antarframe di 480×270 dengan Lucas–Kanade maju dan balik, lalu fit transformasi kemiripan RANSAC. Ambil setidaknya 23 inlier, 52% fitur, 6 dari 12 sel, skala 0,8–1,23 dan rotasi absolut di bawah 10° per pasangan. Gabungkan 5, 4 atau 3 langkah untuk 30, 23,976 atau 18 fps. Semua pasangan harus lolos dan kontras P95−P05 awal melebihi 32. Jendela bertumpang tindih. Cut, kilat dan aksi cepat sering gagal sehingga median cenderung mewakili bagian yang tenang.
- Lacak fitur lokal terpilih di lebar 960, korelasi ternormalisasi di atas 0,73, lalu konversi posisi ke 1920. Untuk gedung gunakan pencocokan multiskala pada tiga patch. Skala diukur dari dimensi patch. Lintasan dan panjangnya dipengaruhi laju sampling.
- Luma tampilan Y′ ≈ 0,2126 R′ + 0,7152 G′ + 0,0722 B′ pada RGB hasil decode 8-bit, seluruh frame termasuk bar. Terang berarti Y′ ≥ 235. Hampir diam berarti rata-rata absolut selisih luma antarframe < 0,5. Area Gokurakugai tetap di layar (x,y,w,h) 279,172,72,55 dan 148,136,54,90 pada 480×270. Perubahan isi juga memengaruhi angka. Ini ukuran gambar akhir, bukan intensitas lampu dalam ruang fisik.
