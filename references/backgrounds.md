# Standar background Growtopia

[Skill pembuatan latar](../skills/growtopia-background/SKILL.md) · [Perbandingan set dan komposit](../skills/growtopia-background/references/showcase.md) · [Kamar interaktif](../skills/growtopia-background/references/room.html) · [Kalkulator cadangan tepi](../skills/growtopia-background/references/projection.md)

Mulai dari hal yang harus dilihat penonton. Pada gambar di bawah, mata bergerak dari wajah di kanan menuju meteor di kiri. Langit menyediakan ruang untuk lintasannya. Tepi bukit mengikat telapak ke tanah. Rumput gelap di dekat lensa memberi jarak ke tokoh.

![Bukit dan meteor di After the Bell](../assets/after-the-bell/f493.jpg)

Untuk latihan dari satu film lengkap, buka [set Sinner’s Voice](sinners-voice-backgrounds.md). Ikuti proyeksi panggung, lima bidang kamar, transisi dua dunia di balik gitar dan tes kamera ranjang.

## Susun ruang dari aset GT

1. Tandai horizon, arah tatapan, letak kaki, jalur prop dan sumber cahaya. Sisakan ruang untuk rambut, tangan serta gerak susulan. Pilih satu garis ruang yang masih bisa dikenali saat kamera bergerak.
2. Bangun tempat baru dengan blok, tekstur cuaca, item dan potongan sprite dari koleksi Growtopia. Bedakan bentuk besar lewat skala dan tumpang tindih. Gunakan 3D untuk kedalaman, perspektif dan pencahayaan. Pertahankan tepi piksel pada objek yang sedang dilihat.
3. Pisahkan langit dan awan, kota atau bukit jauh, dinding dan kusen, bidang tokoh, lalu benda dekat. Siapkan gambar di balik penghalang agar gerak samping bisa membuka area baru. Tambahkan ruang di luar bingkai sesuai batas gerak kamera.
4. Gunakan bentuk dekat yang memang ada di lokasi. Pipa di jembatan, kaki kursi di kelas atau rumput di bukit bisa masuk dari tepi. Jangan menutup mata, genggaman, titik benturan atau telapak saat itu penting.
5. Rancang satu arah cahaya. Redupkan kontras dan ketajaman dengan jarak. Jaga warna bayangan tetap terkait dengan langit atau ruangan. Batasi bloom pada sumber terang. Tambahkan grain halus setelah mengecilkan gambar ke resolusi tayang.

## Dua belas contoh latar

![Kumpulan langit, kota, bukit, dan kelas tanpa pemeran](../assets/after-the-bell/backgrounds.jpg)

| Baris | Kiri | Tengah | Kanan |
| --- | --- | --- | --- |
| 1 | Langit siang, ruang untuk pesawat | Kota jauh hilang dalam kabut | Gedung dekat memberi skala |
| 2 | Menara malam dan kabel | Reruntuhan membingkai portal | Cahaya kota di celah tengah |
| 3 | Langit malam untuk potret | Punggung bukit dan siluet | Awan senja untuk transisi |
| 4 | Air dan pantulan | Kelas hangat | Kelas malam, kusen tetap dikenali |

Gunakan pasangan kelas siang dan malam untuk memeriksa kesinambungan bentuk. Gunakan danau untuk menguji apakah bayangan pantul berawal dari tempat kaki menyentuh air. [Lihat danau dengan tokoh](../assets/after-the-bell/f365.jpg).

## Parallax dengan kamera perspektif

![Cangkir, kamera film dan kusen kelas](../assets/after-the-bell/f268.jpg)

Di [rig Depth](../scripts/depth18/), setiap bidang memuat gambar GT datar. Parameter `d = 1/Z` menentukan kebalikan jarak. Kamera menggeser pusat proyeksi agar bidang tokoh tetap terarah ke sasaran saat bergerak ke samping. `d = 0` khusus elemen layar. Pakai nilai positif kecil untuk langit.

| Bidang kelas | d | Perubahan X relatif ke bidang tokoh |
| --- | ---: | ---: |
| Kota jauh | 0,295 | +105,6 px |
| Kusen | 0,735 | +40,2 px |
| Tokoh | 1,000 | 0 px |
| Meja dan cangkir | 1,410 | −63,3 px |

Angka ini dihitung dari titik tengah tiap bidang di frame 262 dan 272 pada master 1080p, dengan arah positif ke kanan. Nilai ini khusus shot tersebut. Posisi prop juga bisa berubah karena akting. Pilih jarak baru sesuai skala set.

## Sebelum render penuh

- Putar gerak tanpa partikel. Bandingkan dua benda yang diam di dunia. Tepi dekat harus membuka atau menutup bagian latar secara konsisten.
- Periksa sudut frame saat kamera paling jauh, saat roll maksimum dan ketika fokus berpindah. Cari celah transparan, ujung kabel lepas atau pengulangan tekstur.
- Proyeksikan kaki, permukaan pijakan dan bayangan kontak bersama. Cek posisi tumit di awal, tengah dan akhir. Gerakkan bahu atau kepala relatif terhadap tumpuan.
- Tonton dalam ukuran kecil. Bila semua bidang sama terang, sederhanakan pola tepat di belakang wajah. Saat kembali ke 100%, pastikan garis mata dan aksesori masih terbaca.

[Studi kamera Daren](daren-camera.md) · [Standar karakter](characters.md) · [Galeri](gallery.md)
