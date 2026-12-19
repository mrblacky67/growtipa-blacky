# Sinner’s Voice · Dari konser ke ranjang kosong

[Animasi karakter](sinners-voice-animation.md) · [Set, kamera dan cahaya](sinners-voice-backgrounds.md) · [Kode dan urutan render](../scripts/sinners-voice/) · [Kredit](../scripts/sinners-voice/Film/Cut07/Sinners%20Voice%20-%20YouTube%20Description.txt)

Rushia pulang dari konser Batak Blyss dengan satu gerakan teringat jelas di kepalanya, yaitu cara sang gitaris memetik senar. Dalam latihan, setiap kesalahan mengembalikannya ke konser. Saat ia akhirnya membayangkan diri di panggung, satu potongan gambar memperlihatkan tangannya masih memetik udara di kamar.

![Rushia di antara gitar dan not yang melayang, frame 2191 dari master 4:3](../assets/sinners-voice/f2191.png)

[Frame asli 2191](../assets/sinners-voice/f2191.png) dipakai sebagai pilihan thumbnail. Wajah, arah pandang dan gitar tetap terbaca saat gambar diperkecil. PNG ini berasal langsung dari master, tanpa tambahan teks atau crop.

## Tentukan sambungan sebelum membuat shot

Master Cut 07 memakai **1440 × 1080 · 4:3 · 15 fps · 2.923 frame · 03:14,867**. Angka ini khusus film ini. Frame di halaman ini dihitung dari nol untuk seluruh film. Skrip tiap adegan menghitung ulang dari nol.

| Frame master | Waktu mulai | Yang menghubungkan gambar |
| --- | --- | --- |
| 0–824 | 00:00 | [The Concert](../scripts/sinners-voice/scene1/Concert12/film.py). Arah pandang Rushia mengantar penonton dari kerumunan ke petikan. Ia memejam saat kerumunan hilang. |
| 825–839 | 00:55 | Hitam dan hening tepat 15 frame. |
| 840–1289 | 00:56 | [The Wall](../scripts/sinners-voice/scene2/Cut06/timing.py). Lampu meredup, gitar terseret di pintu. Mata, fret, dan titik petik bergantian menghubungkan latihan dengan panggung. |
| 1290–1589 | 01:26 | [Suara batin](../scripts/sinners-voice/Film/Cut07/paper.py). Bunga tumbuh pada gelombang suara. Api bergerak dari kelopak ke batang. |
| 1590–1889 | 01:46 | [Slipping](../scripts/sinners-voice/scene3/Cut05/film.py). Rushia tampil solo. Gambar kamar menyela tanpa mengganti fase gerak tangan. |
| 1890–1949 | 02:06 | [Peralihan](../scripts/sinners-voice/scene4/Cut05/blink.py). Empat detik pertama lagu kedua masih berisi panggung dan tangan kosong di kamar. |
| 1950–2622 | 02:10 | [Run](../scripts/sinners-voice/scene4/Cut05/chart.py). Rushia mulai berlari saat vokal masuk. Dunia berganti di balik gitar, tiang dan ingatan. Putus tepat sebelum benturan. |
| 2623–2922 | 02:54,867 | [Ward](../scripts/sinners-voice/scene5/Cut06/match.py). Dua detik hitam dengan sisa vokal, monitor statis, lalu gitar dan bunga di ranjang kosong. |

## Potong pada gerakan yang masih bisa dikenali

| Konser, f725 | Setelah potongan, f733 |
| --- | --- |
| ![Rushia memejamkan mata di kerumunan](../assets/sinners-voice/f0725.jpg) | ![Rushia mulai membuka mata di venue gelap](../assets/sinners-voice/f0733.jpg) |

**Latihan.** Tentukan titik perhatian sebelum memasang kamera. [concert.py](../scripts/sinners-voice/scene2/Cut06/concert.py) memanggil rig konser, mengukur mata, fret dan petikan lalu menyimpan koordinat layarnya. [acting.py](../scripts/sinners-voice/scene2/Cut06/acting.py) memakai koordinat itu ketika kembali ke rumah. Bandingkan dua frame di sekitar cut. Mata penonton seharusnya bisa diam meski ruangan berubah.

Di Scene 2, f118–125 mengangkat tangan, f126–133 meneruskan petikan dengan gitar listrik, f134–148 memperlihatkan pemainnya. Setelah f247, tempo naik dari sekitar 186 ke 200, 216 dan 225 BPM. Delapan potongan terakhir di f420–443 masing-masing berdurasi tiga frame. Enam frame hitam mengakhiri latihan. [check_edit.py](../scripts/sinners-voice/scene2/Cut06/check_edit.py) memeriksa perpindahan titik perhatian dan waktu aksen audio.

| f1813 · panggung | f1814 · kamar |
| --- | --- |
| ![Petikan dalam bayangan Rushia](../assets/sinners-voice/f1813.jpg) | ![Tangan yang sama bergerak tanpa gitar](../assets/sinners-voice/f1814.jpg) |

**Halusinasi.** Ambil pose dari waktu yang sama di kedua set. Pertahankan sudut kepala, ukuran mata, dan arah tangan. Ubah keberadaan gitar, warna cahaya, dan tempat. Di [score.py](../scripts/sinners-voice/scene3/Cut05/score.py), `room_spans` memilih kapan kamar muncul. Di ujung adegan, percepat pergantian tempat sebelum mengubah aksi menjadi lari.

## VO, bunga dan tipografi

| f1321 | f1375 | f1539 | f1557 |
| --- | --- | --- | --- |
| ![Batang muncul](../assets/sinners-voice/f1321.jpg) | ![Bunga mekar](../assets/sinners-voice/f1375.jpg) | ![Api di kelopak](../assets/sinners-voice/f1539.jpg) | ![Api mencapai batang](../assets/sinners-voice/f1557.jpg) |

1. [sound.py](../scripts/sinners-voice/scene3/Cut05/sound.py) memisahkan suara tengah, suara ganda, kamar dan panggung. Fungsi `bitcrush` mengurangi ketelitian kuantisasi dari 16 ke sekitar 3,5 bit secara bertahap. Suara ganda lebih dulu terdengar kasar. Periksa apakah kata terakhir masih bisa dipahami.
2. [voice.py](../scripts/sinners-voice/Film/Cut07/voice.py) membaca VO asli untuk menggerakkan gelombang. Pusatnya di y = 540. [paper.py](../scripts/sinners-voice/Film/Cut07/paper.py) menjaga pangkal Daisy di x = 720 dengan tumpang tindih satu piksel. Ukuran akhir bunga 68% dari rancangan awal.
3. [flame.glsl](../scripts/sinners-voice/Film/Cut07/flame.glsl) dan [silver.glsl](../scripts/sinners-voice/Film/Cut07/silver.glsl) membentuk tepi terbakar dan cahaya putih. Api mulai sekitar 16,24 detik sejak VO. Saat memeriksa arah api, posisi pusat bagian menyala harus bergerak ke bawah, sementara pangkal tetap terkunci.
4. [captions.py](../scripts/sinners-voice/Film/Cut07/captions.py) meraster 11 cue pada skala 4×. Montserrat Regular dan Italic 38 px berbagi garis dasar. Hanya *paper*, *bloom*, *yours*, *again* kedua dan *grow* yang berubah gaya. [SRT](../scripts/sinners-voice/Film/Cut07/VO%20-%20English.srt) menyimpan teks polos pada waktu film.

## Musik dan akhir film

- [Konser](../scripts/sinners-voice/scene1/Concert12/concert_mix.py) mengambil *Color* dari 188,42 detik. Saat kamera ikut sudut pandang penonton, kurangi frekuensi tinggi dan tambah pantulan ruang. Suara kerumunan putus di sekitar frame 727.
- [Latihan](../scripts/sinners-voice/scene2/Cut06/ramp.py) menempatkan *Dreamy Cinematic Riser* sehingga puncaknya jatuh di 29,571 detik, sesaat sebelum hening pada 29,6 detik.
- [Lari](../scripts/sinners-voice/scene4/Cut05/mix.py) mengambil *Dareka no Kamisama ni Naritakatta* tepat dari sampel 8.640.000 pada 48 kHz. Ekor gitar lagu sebelumnya mereda di bawah intro. Uji sinkron dengan korelasi audio pada posisi 03:00, 03:26 dan 03:44 lagu.
- [Monitor](../scripts/sinners-voice/scene5/Cut06/sound.py) berbunyi pada f38, f50 dan f62 lokal. Nada panjang mulai f74. [script_title.py](../scripts/sinners-voice/scene5/Cut06/script_title.py) membangun huruf dengan kurva Bézier kubik dan tekanan pena. Tulisan muncul di tengah saat kamera menjauh, sekitar f117–189.

![Judul Sinner’s Voice di atas gitar dan bunga](../assets/sinners-voice/f2912.jpg)

## Pemeriksaan akhir

[assemble.py](../scripts/sinners-voice/Film/Cut07/assemble.py) menggabungkan delapan bagian sepanjang 825 + 15 + 450 + 300 + 300 + 713 + 20 + 300 frame. Campurkan PCM lebih dulu agar posisi suara tetap tepat di batas bab. Verifikasi 9.353.600 sampel per kanal, lima bab, dan seluruh 2.923 frame dengan [verify.py](../scripts/sinners-voice/Film/Cut07/verify.py). [check_type.py](../scripts/sinners-voice/Film/Cut07/check_type.py) membandingkan tulisan pada video jadi dengan bentuk huruf asli.
