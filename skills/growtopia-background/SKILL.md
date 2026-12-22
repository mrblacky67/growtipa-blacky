---
name: growtopia-background
description: "Rancang, bangun, atau tinjau background Growtopia untuk film, MV, dan gambar diam. Gunakan untuk permintaan BG GT, set interior atau eksterior, latar 2,5D, parallax, lighting, bayangan kontak, pantulan, dan kontinuitas latar antarshot."
---

# Latar Growtopia

Baca brief terbaru dan periksa aset serta shot di kedua sisi cut. Pertahankan format, desain karakter dan arah gerak yang sudah dipilih. Untuk lokasi baru, buat denah dan pencahayaan yang sesuai cerita. Ambil teknik yang relevan dari [showcase](references/showcase.md). Di sana ada set kosong, komposit dengan tokoh, serta contoh satu lokasi yang berubah.

## Pastikan format sebelum menyusun latar

Periksa rasio gambar aktif dan resolusi keluaran yang sudah disepakati untuk proyek ini. Jika ada yang belum jelas, tanyakan hanya yang kurang. Tunggu jawaban sebelum menyusun komposisi, membuat set, atau merender tes. Jika keduanya belum jelas, tanyakan sekaligus.

> “Mau anamorphic (sekitar 2,39:1), 4:3, atau 16:9 normal? Resolusinya mau 1080p, 1440p, 4K, atau ukuran lain?”

Ikuti ukuran khusus jika diminta. Untuk anamorphic, pastikan apakah pengguna mau file lebar tanpa bar atau gambar lebar dengan bar hitam jika pilihan itu belum jelas. Pertahankan format yang sudah dipilih untuk adegan lanjutan dan revisi.

## Mulai dari posisi penonton

1. Catat apa yang dilihat pertama, apa yang terungkap kemudian, dan bagian mana yang harus tetap kosong. Misalnya, “Mata mengikuti pagar ke boneka di kanan. Siluet bianglala tetap terlihat saat tokoh mendekati kios.”
2. Buat sketsa nilai terang, sedang dan gelap. Tandai horizon, titik hilang, tinggi kamera, garis jalan, dua penanda ruang yang diam, serta pijakan tokoh. Ukur di area gambar aktif, di dalam bar hitam jika ada.
3. Tes siluet dengan pose terlebar, termasuk rambut, alat atau mesin di luar badan. Cek juga setelah tokoh berpindah. Redakan pola dan kontras di belakang mata. Sisakan ruang ke arah tatapan atau tujuan. Pastikan lokasi masih bisa dikenali setelah tokoh disembunyikan.

## Bangun set yang bisa digerakkan

- Gunakan koleksi GT milik pengguna. Cari `GT_PNG`, direktori `assets/Growtopia_Extracted_PNG` di akar repo, atau direktori yang sama pada instalasi `growtopia-blacky` di sebelah skill ini. Cocokkan `name` dan `id` di `items_index.json`, lalu gabungkan `output_png` dengan akar koleksi. Ambil cuaca di `05_backgrounds_weather_and_scenes`. Simpan daftar item, potongan, pivot, skala dan palet bersama set.
- Bangun bentuk besar dahulu. Tumpuk dan warnai ulang ubin untuk material yang konsisten. Pertahankan skala piksel pada kedalaman yang sama. Tetapkan asal tekstur di dunia agar sambungan papan tidak merayap saat kamera bergerak.
- Pisahkan bidang hanya ketika penutupan, gerak, fokus atau cahaya perlu berbeda. Pakai kartu untuk siluet jauh dan dinding datar. Gunakan lantai perspektif atau volume bertekstur GT jika kamera bisa melihat sisi benda, berputar di sudut bangunan, atau melihat bangunan runtuh. Gambar juga area yang awalnya tersembunyi.
- Gunakan satu proyeksi untuk set, tokoh, properti, lampu dan bayangan. Tempatkan telapak dan pusat bayang kontak pada titik lantai yang sama. Periksa pantulan dari titik pertemuan itu. Hubungkan kabel ke isolator dalam koordinat tiang agar kemiringan keduanya konsisten.
- Rancang satu pergerakan utama atau kamera diam. Saat kamera bergerak ke kanan relatif terhadap subjek terkunci, latar jauh bergeser ke kanan dan bidang dekat ke kiri. Uji penanda dengan gerak karakter, partikel dan guncangan dimatikan. Baca [proyeksi dan pemeriksaan tepi](references/projection.md) jika melakukan truck, dolly, rotasi atau perpindahan fokus.

## Satukan cahaya

Tentukan sumber, permukaan penerima, penghalang dan bagian gelap yang akan dipertahankan. Nyalakan satu sumber setiap kali. Lihat perubahan di lantai, tepi properti, badan dan sisi yang tertutup. Bayang kontak kecil dan pekat di tumpuan. Lebarkan penumbra sesuai jarak benda dari permukaan dan ukuran sumber. Untuk gerhana, gunakan cahaya langit pada bidang bayang dan batasi rim ke sisi yang melihat langit.

Campurkan warna udara menurut jarak. Kurangi detail dan kontras secara bertahap. Pertahankan tepi fokus yang jelas di bidang aksi. Blur satu kelompok yang sebidang dalam RGBA premultiplied dengan ruang ekstra di pinggir. Periksa tepian setelah komposit di atas warna terang dan gelap. Seimbangkan warna dan exposure sebelum bloom. Tambahkan grain halus sesudah pengecilan ke resolusi tayang. Pasang matte terakhir.

## Tinjau sesuai tugas

- **Membuat set.** Simpan set kosong, susunan lapisan yang dapat diedit, dan bila ada rig, satu komposit uji pada pose terlebar. Untuk shot bergerak, bandingkan awal, titik gerak terjauh dan akhir. Gunakan fps proyek untuk tes gerak.
- **Memperbaiki set.** Tunjukkan frame dan penanda yang bermasalah, jelaskan penyebabnya, lalu bandingkan titik yang sama setelah perbaikan. Lihat [contoh diagnosis](references/projection.md#diagnosis-per-shot).
- **Sebelum menyerahkan.** Periksa pada ukuran kecil untuk arah pandang dan pada 100% untuk garis piksel, kebocoran alpha, focus blur, tumpuan dan ujung kabel. Untuk video, periksa hasil enkode di sekitar cut atau benturan. Catat batas yang belum teruji. Ikuti keputusan pengguna untuk publikasi.
