# Standar sinematik Growtopia Blacky

Mulai dengan ide, set, pemeran, animasi dan grade baru. Simpan karya lama sebagai arsip. Untuk setiap shot, tulis apa yang dilihat tokoh, apa yang berubah, dan akibat yang sempat kita lihat. Utamakan brief terkini. Tanggal kajian 18 Desember 2026.

Untuk kamera, parallax, fokus, cahaya dan ritme, pakai [studi tujuh video Daren](daren-local-study.md). Saat menilai close-up, bandingkan panjang jalur mata dengan jarak awal ke akhir. Uji kedalaman dengan benda diam dan cahaya dengan melihat sumber, bidang penerima dan bayangan secara terpisah.

## Ruang, tekstur dan cahaya di ladang

[Ashita Field](https://streamable.com/v82gik) berdurasi 20 detik pada 24 fps. Dua cut jatuh di 7 dan 14 detik. Ukur dari area gambar 960 × 720 di dalam video 1280 × 720. Sisihkan kedua pilar hitam saat menghitung proporsi.

- **Detik 2.** Kepala menempati kira-kira x 507–703, y 376–508. Pusat di 63% lebar dan 61% tinggi, dengan lebar kepala 20% gambar aktif. Menara di kiri mengimbangi massa tokoh di kanan. Kabel mengarah ke ruang di sekitar kepala. Langit dibiarkan luas. Mulai di sini untuk wide sepi, kemudian sesuaikan ruang dengan arah tatapan. Hindari kabel atau tepi objek yang menempel di mata, rambut dan ujung tangan.
- **Detik 9.** Kamera lebih tinggi, pusat kepala sekitar 50% dan 54%. Bidang hijau mengambil alih langit. **Detik 15.** Kepala memenuhi sekitar 79% lebar. Cahaya latar krem memberi kontras dengan rambut. Untuk satu take, perpindahan fokus dari lingkungan ke mata bisa dibantu gerak kepala, perubahan cahaya dan fokus lensa.
- **Kedalaman.** Tumpuk rumput dekat yang lembut di atas badan bawah. Taruh rumput lebih tajam di sisi figur. Jauhkan rumput berbunga dari interaksi tangan. Kurangi kontras bukit dan kabel sesuai jarak. Buat tiap bidang merespons angin yang sama dengan sedikit keterlambatan.
- **Shading.** Mulai dengan sumber luas dari langit. Tahan dahi dan mata di bawah bayang rambut, beri pantulan rumput pada rahang dan leher. Sisakan detail pada rambut, lipatan baju, sela jari dan bayang kontak. Pada sampel wide, RGB rambut sekitar 40/48/35, pipi dalam bayang 136/119/78, langit biru 181/224/224, putih 247/251/252. Dalam backlight, jaga agar rim light hanya tampak di sisi yang menghadap sumber.
- **Grain.** Dari area relatif rata pada wide, simpangan residu detail halus langit sekitar 2 tingkat dalam 8 bit, rambut 1,8, putih paling terang sekitar 0,5–0,7. Angka ini juga mengandung kompresi. Mulai dari grain luminans bergerak sesudah downsample, kecilkan di highlight, lalu periksa video terkompresi pada 100%. Jaga langit tetap lembut dan garis sprite tetap tegas.
- **Acting dan suara.** Pada 18,21 detik mata terbuka, 18,29 tertutup, 18,38 separuh, 18,46 terbuka. Geser pandangan sebelum menoleh. Kedip bisa mengantar perubahan perhatian. Pertahankan lapisan serangga dan angin melewati cut. Sisakan ruang untuk suara kontak yang lebih dekat.

## Acting dan hubungan benda

Untuk duel, POV dan benturan, ikuti [panduan kamera aksi](action-camera.md). Kamera Jackpot GT · Rush menjadi contoh buruk yang perlu dihindari.

[Rise Against The Terminator, Phnw](https://www.youtube.com/watch?v=TvQPouaHNik) dikaji lewat contact sheet, sampel visual dan playback pilihan.

- [00:35–00:46](https://www.youtube.com/watch?v=TvQPouaHNik&t=35s). Tong dan pagar membagi kedalaman. Kepala, badan dan tangan membuat arah reaksi jelas.
- [01:39–01:55](https://www.youtube.com/watch?v=TvQPouaHNik&t=99s). Cangkir, remote, tangan, layar TV dan benda di sisi seberang menjelaskan orientasi ruang. Tentukan posisi prop dan arah tatap sebelum mengganti sudut.
- [04:15–05:35](https://www.youtube.com/watch?v=TvQPouaHNik&t=255s). Berganti antara ekspresi dekat dan dua tokoh untuk menjaga geografi dialog.
- [06:58–07:24](https://www.youtube.com/watch?v=TvQPouaHNik&t=418s). Tunjukkan jarak lawan, ancang-ancang, kontak, dan reaksi dalam urutan yang jelas. Puncak partikel, cahaya dan guncangan singkat mengikuti benturan.

## Komposisi, perubahan warna dan tekstur

- [Walsii](walsii.md) mengindeks 26 edit publik dan 7 siaran. Pelajari transisi objek lewat bentuk, perpindahan dari siluet ke skala kecil, dan jeda gelap sebelum suhu warna beralih. Pada satu take, pilih satu aksen yang membawa perhatian dari tempat ke tempat. Jaga wajah terbaca ketika foreground gelap melewatinya.
- [Sleepy Charlie, 01:09–01:14](https://www.youtube.com/watch?v=676Yn7cabx4&t=69s) memperlihatkan S-Log3, Rec.709, kemudian Cincell. Pada contoh taman, hijau mengarah ke olive, highlight lebih hangat dan objek merah tetap menonjol. Aset PNG sudah berwarna sRGB. Pertahankan input itu, seimbangkan exposure, pisahkan warna bayang dan cahaya, lembutkan highlight dan ekspor SDR Rec.709. Hindari transformasi log kamera pada sprite. Uji wajah serta item penting pada gambar yang sama sebelum dan sesudah grade.
- [Tamino, Raven oleh Thibaut Grevet](https://vimeo.com/1228697751). Perhatikan jalan yang terurai jadi sapuan merah muda saat 00:14–00:30, bingkai jendela dan kepala dalam backlight pada 00:34–00:44, serta kebun bergaris mendatar dengan tubuh gelap sebagai jangkar sekitar 01:04–01:22. Pada 01:42–01:54, langit dan ladang menembus potret. Sekitar 02:42, nyala kecil cukup untuk menarik perhatian di bidang biru tua. Dalam lari lateral 03:00–04:26, kamera akhirnya mendahului pelari. Pakai satu bagian tajam sebagai penunjuk arah di tengah blur atau eksposur ganda.

### Sampel palet kerja

Warna di bawah adalah median RGB di sekitar persentil luminans 10, 50 dan 92 dari pratinjau terkompresi. Gunakan untuk membaca perubahan hubungan warna. Ini bukan LUT atau pengukuran kamera terkalibrasi.

| Sampel | Gelap | Tengah | Terang |
|---|---|---|---|
| Ashita 2 dtk | #234419 | #A2D3CF | #E9F7F7 |
| Ashita 9 dtk | #183313 | #618B3C | #B6D66C |
| Ashita 15 dtk | #081011 | #5A6C3B | #D8D79A |
| Sleepy Charlie 72 dtk | #323130 | #565353 | #898A8C |
| Sleepy Charlie 73 dtk | #1D1A19 | #554F4E | #B2B1B5 |
| Sleepy Charlie 74 dtk | #04100F | #253424 | #99AE84 |
| Walsii, Gift 49 dtk | #0E0B0C | #3A1F19 | #E4A95E |
| Walsii, Gift 52 dtk | #020A16 | #BCD6B3 | #FFFFD7 |

## Surealisme

- [palekirill](https://x.com/palekirill/status/2133598383545663759). Massa bangunan yang akrab terangkat bersama vegetasi. Detail yang terlepas dan siluet berkabut memberi jarak. Pertahankan gravitasi pada akar, pakaian dan debu agar anomali besar terasa disengaja.
- [orangepeelP67](https://x.com/orangepeelP67/status/2133268308715782634). Kawanan membentuk aliran melengkung, berganti dari gelap ke terang saat melewati massa daun keemasan. Cahaya merah terowongan dan figur melayang memberi pilihan lain untuk adegan berbeda. Desain jalur gerak besarnya dulu. Variasikan ukuran, kepadatan dan fase kepakan setelah jalur terbaca.
- Dalam uji orisinal *Beralamat Langit*, kupu-kupu hinggap di tangan lalu kembali ke jendela yang menyala. Penonton bisa mengikuti satu penyebab visual dari awal sampai akhir. File uji berada di D:/claude/growtopia-beralamat-langit/. Tunggu umpan balik Blacky sebelum menjadikan uji itu patokan baru.

## Pemeriksaan

1. Untuk uji shot ikuti durasi dan framing dari brief. Bila meminta 4:3 dan 1080p, buat gambar aktif 1440 × 1080 dengan piksel persegi. Gunakan 18 fps untuk After the Bell dan MV sejenis, serta 24 fps untuk animasi lain kecuali brief terbaru menentukan laju lain. Ikuti [panduan kamera Daren](daren-local-study.md), [standar background](backgrounds.md) dan [standar karakter](characters.md). Samakan laju gambar tes, render dan hasil ekspor. Hindari teks dan palang hitam tambahan.
2. Untuk film panjang, tinjau contoh shot tenang dan aktif sebelum melanjutkan semua shot. Periksa kontak tangan dan prop, tumpuan kaki, lintasan mata, siluet dan arah cahaya dengan efek dimatikan lalu dinyalakan.
3. Putar hasil enkode dan periksa detail bayangan, grain, fase gerak, clipping, audio dan waktu aksi. Jangan mengganti adegan yang tenang dengan efek kamera tanpa sebab.
