# Showcase · Latar Growtopia

[Skill](../SKILL.md) · [Proyeksi dan tes tepi](projection.md) · [Demo kamar interaktif](room.html)

Empat studi dari *Lonely Fight* dan satu dari *Sinner’s Voice*. Klik gambar untuk melihat ukuran aslinya. Latar kosong dirender dari set produksi dengan lapisan tokoh dimatikan. Komposit pembanding memakai kamera yang sama dengan pasangannya. Nomor di bawah memakai frame lokal mulai dari nol.

## 01 · Gerhana di pesisir

[![Pesisir kosong dengan kota di kiri, gerhana di kanan, dan dua tiang pembingkai](../assets/coast.jpg)](../assets/coast.jpg)

| Sebelum gelombang · f748 | Kota pecah · f782 |
| --- | --- |
| [![Tokoh melintas di jalur sempit di depan pagar](../assets/coast-cast.jpg)](../assets/coast-cast.jpg) | [![Pantulan jingga muncul di bawah gedung yang hancur](../assets/fireball.jpg)](../assets/fireball.jpg) |

**Lonely Fight · Scene 2 · Cut 05**

Langit dan punggung bukit membentuk bidang jauh. Massa kota di kiri membuat celah terang di kanan cukup luas untuk kepala robot. Air memisahkan kota dari pagar. Reruntuhan dan kilap jalan menahan bagian bawah bingkai.

- Bangun atap bertingkat dan sisi gedung pada jarak berbeda. Campur kabut menurut jarak masing-masing. Gunakan satu horizon untuk laut dan fondasi kota.
- Tempatkan dua tiang dalam gambar dan satu di luar tiap sisi. Bentangkan tiap kabel dari isolator ke isolator. Tambahkan lengkung dan getaran di tengah. Pada render ini cakupan kabel dihitung pada empat kali resolusi sebelum dikecilkan.
- Render garis pantai dan cahaya ledakan dulu. Ambil pantulan dari hasil itu, pecah dengan riak air, lalu tumpuk pagar, jalan, tokoh dan percikan. Cek bahwa api di kiri memengaruhi air di bawahnya.

## 02 · Petunjuk di taman bermain

[![Bianglala, bendera dan kios hadiah tanpa tokoh](../assets/midway.jpg)](../assets/midway.jpg)

| Gerbang · f35 | Kios · f121 |
| --- | --- |
| [![Komposit awal dengan robot dan gerbang](../assets/midway-cast.jpg)](../assets/midway-cast.jpg) | [![Kamera mendekat ke boneka di kios](../assets/booth.jpg)](../assets/booth.jpg) |

**Lonely Fight · Afterimage · Cut 04**

Boneka di ujung kanan adalah alasan kamera bergerak. Ikuti tepi atap kios dan lingkaran bianglala. Keduanya masih bisa dikenali sesudah berganti ukuran shot. Papan jalan tetap mengarah ke tujuan yang sama.

Pada f40–120, satu gerakan menghubungkan dua bagian edit. Untuk progres `u` dari 0 sampai 1, gunakan `q = u³(10 − 15u + 6u²)`. Di set ini, besar tiap bidang mengikuti `1 + 0,315 q d`. Langit memakai bobot 0,22, bianglala 0,49, lantai dan kios 1,00, penghalang depan 1,25. Kamera mengarah ke titik di jalan. Gambar ulang bayang boneka di atas bangku dari proyeksi yang sama. Bobot ini milik rig taman bermain.

## 03 · Hutan di depan lensa

| Latar · f665 | Dengan tokoh · f665 |
| --- | --- |
| [![Batang dekat dan pepohonan jauh berkabut](../assets/forest.jpg)](../assets/forest.jpg) | [![Wajah tampak di celah pepohonan](../assets/forest-cast.jpg)](../assets/forest-cast.jpg) |

**Lonely Fight · Afterimage · Cut 04**

Bedakan ketebalan dan jarak batang dekat. Sisakan satu bukaan yang lebih panjang untuk tatapan tokoh. Pohon dekat dapat menutupi sebagian mesin saat ia lewat. Pertahankan siluet wajah pada momen reaksi. Periksa apakah batang melintas keluar bingkai secara utuh pada gerak kamera tercepat.

## 04 · Desa menjadi abu

| Api mulai merambat · f696 | Puncak · f746 |
| --- | --- |
| [![Atap desa sebelum api mencapai pusat permukiman](../assets/before.jpg)](../assets/before.jpg) | [![Atap menghitam dan langit memantulkan warna api](../assets/ashes.jpg)](../assets/ashes.jpg) |

[![Karakter berjalan melewati desa yang tinggal bara](../assets/cinders-cast.jpg)](../assets/cinders-cast.jpg)

**Lonely Fight · Afterimage · Cut 04 · f810**

Kunci posisi fondasi, garis atap dan batas pohon. Simpan waktu tibanya api per bagian dinding dalam koordinat set. Variasikan ketahanannya menurut material. Gelapkan kayu, munculkan tepi bara, lalu hilangkan cakupan bagian yang sudah jadi abu. Lepaskan serpihan dari bagian itu ke arah angin. Jaga bukit, pagar dan bulan gerhana tetap di posisi semula. Perubahan api terbaca dari warna permukaan di sekitarnya.

## 05 · Loteng Rushia

| Cahaya jendela dominan | Lampu meja dominan |
| --- | --- |
| [![Versi siang dengan cahaya masuk dari kiri](../assets/room-day.jpg)](../assets/room-day.jpg) | [![Versi malam dengan genangan cahaya di meja](../assets/room.jpg)](../assets/room.jpg) |

[![Rushia bermain gitar di celah antara meja dan ranjang](../assets/room-live.jpg)](../assets/room-live.jpg)

**Sinner’s Voice · The Wall · Cut 06**

Rekonstruksi dengan pose f172, kamera lebar yang dikunci dan dua kondisi cahaya. Format 1440 × 1080. Pertahankan jam, meja dan ranjang di tempatnya. Gunakan kusen depan dan tumpukan buku untuk mempersempit pandangan. Biarkan bidang karpet di tengah cukup tenang untuk tangan dan gitar.

| Item GT | ID item | Pemakaian |
| --- | ---: | --- |
| Wooden Pagoda Wall | 4214 | Potongan kaki dan bibir meja |
| Wooden Pagoda Door | 4218 | Panel laci |
| Retro Computer | 10568 | Cangkang monitor, lalu bukaan layar dibuat terpisah |
| Table Lamp | 460 | Sumber cahaya hangat di sisi monitor |
| Potted Daisy | 1108 | Aksen kecil di ujung kiri meja |

**Coba sendiri.** Unduh [room.html](room.html) dengan **Download raw file** lalu buka di browser. Delapan tekstur tersimpan di dalam berkas. Geser ke +80, matikan parallax, lalu hidupkan lagi. Matikan kusen untuk melihat ruang tersembunyi. Geser ke +115 untuk menemukan sisi yang kehabisan tekstur. Demo menyederhanakan cahaya dan tidak memuat tokoh.

Semua gambar *Lonely Fight* di sini memakai area aktif 1920 × 804. Hasil ini memperlihatkan set sebelum pemasangan bar hitam. Gunakan contoh untuk mempelajari teknik, lalu sesuaikan komposisi, warna dan gerak dengan brief baru.
