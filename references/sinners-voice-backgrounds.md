# Sinner’s Voice · Membuat latar, kamera dan cahaya

[Alur film](sinners-voice.md) · [Animasi](sinners-voice-animation.md) · [Skrip produksi](../scripts/sinners-voice/) · [Standar background GT](backgrounds.md)

Mulai dengan lantai dan titik perhatian. Tandai satu titik dekat lensa, satu di dekat telapak dan satu di belakang tokoh. Geser kamera sedikit. Ketiganya harus memperlihatkan jarak yang berbeda, sementara telapak dan bayangan kontak tetap bertemu. Setelah itu, pasang lampu dan periksa warnanya pada wajah, properti dan lantai.

## 1. Panggung 2,5D

| Penonton menghadap band | Panggung yang dibayangkan Rushia |
| --- | --- |
| ![Konser dengan rim lampu jingga](../assets/sinners-voice/f0051.jpg) | ![Panggung yang sama dengan Rushia tampil solo](../assets/sinners-voice/f1653.jpg) |

1. [build_kit.py](../scripts/sinners-voice/scene1/Concert12/bg/build_kit.py) membentuk material terpisah dari sprite GT. Sumbernya antara lain item 1596, 1730, 1728, 2646, 1920 dan 4492. Simpan panel atap, rumbai, papan lantai, rangka, speaker, amplifier dan rumah lampu sebagai tekstur yang dapat dipasang berulang. [geometry.json](../scripts/sinners-voice/scene1/Concert12/bg/kit/geometry.json) mencatat ukurannya.
2. Susun langit dan siluet kota, lalu panggung, atap, lampu, pemain, pagar dan barisan penonton. Pisahkan permukaan yang harus saling menutup saat kamera bergeser. Gunakan [venue.py](../scripts/sinners-voice/scene1/Concert12/venue.py) untuk proyeksi. Sumbu X ke kanan, Y ke atas dan Z menuju penonton.
3. Fungsi `lens()` membuat basis kamera dari posisi dan sasaran. Setelah titik dunia masuk ke ruang kamera, `project()` menghitung `x = ox + fX/Z`, `y = oy + fY/Z` dan skala `f/Z`. Gunakan hasil yang sama untuk kaki, instrumen, tiang dan asal sorot lampu. Jika aktor membesar sendiri, periksa apakah skala karakter ikut berubah lagi setelah proyeksi.
4. Untuk pandangan balik, tumpuk [langit](../scripts/sinners-voice/scene1/Concert12/bg/reverse_sky.png), [tanah](../scripts/sinners-voice/scene1/Concert12/bg/reverse_ground.png), [pagar](../scripts/sinners-voice/scene1/Concert12/bg/reverse_fence.png) dan [stan](../scripts/sinners-voice/scene1/Concert12/bg/reverse_stalls.png). Setiap bidang berukuran 1800 × 1350. Area 1440 × 1080 dimulai di (180, 135). Cadangan tepi memberi ruang bagi kamera. Titik hilang jalan di area aktif berada di (720, 640).
5. Tempatkan sumber cahaya pada lensa yang terlihat. Untuk lampu serong, mulai di UV (0,64, 0,55) dari sudut kiri atas. Arahkan berkas ke panggung, beri warna pantulan pada tepi rambut dan instrumen, lalu periksa bayangan di kaki. Di konser solo [film.py](../scripts/sinners-voice/scene3/Cut05/film.py) mengosongkan daftar pemain lain dan menggabungkan sisi lilac, cyan dan peach.

**Fokus instrumen.** Jika simbal tampak terpotong saat blur, periksa batas tekstur. [defocus.py](../scripts/sinners-voice/scene1/Concert12/defocus.py) menggambar pemain, alat, tangan dan cahaya ke satu buffer RGBA dengan warna dikalikan alfa terlebih dahulu. Blur horizontal dan vertikal dapat melewati batas tiap sprite. Komposit kembali setelah siluetnya utuh.

## 2. Rumah sempit, cahaya redup

| Rumah | Di balik tembok | Kamar |
| --- | --- | --- |
| ![Lampu rumah kecil dan redup](../assets/sinners-voice/f0843.jpg) | ![Profil Rushia di pintu](../assets/sinners-voice/f0871.jpg) | ![Kamar, cahaya lokal dan benda depan](../assets/sinners-voice/f0901.jpg) |

[build_room.py](../scripts/sinners-voice/scene2/Cut06/build_room.py) menyiapkan material dan elemen rumah. [suffocate.py](../scripts/sinners-voice/scene2/Cut06/suffocate.py) menyusun loteng 560 × 420. [porch.py](../scripts/sinners-voice/scene2/Cut06/porch.py) membangun fasad, ambang dan daun pintu. Tiga pembuat ini dijalankan berurutan. Semua [lapisan kamar](../scripts/sinners-voice/scene2/Cut06/room/) dapat diperiksa terpisah.

- **Eksterior.** Kunci kamera. Ubah intensitas lampu dan jendela saja. Pertahankan bayangan netral agar rumah tidak berubah menjadi bidang jingga.
- **Pintu.** Dalam [entrance.py](../scripts/sinners-voice/scene2/Cut06/entrance.py), pasang bukaan terang, karpet dan ambang, lalu Rushia dan gitar, terakhir dinding dan daun pintu di depan lensa. Cari sudut gitar yang mempertahankan bagian terbawah bodi di karpet saat lehernya mengikuti telapak. Biarkan dinding menutupi tokoh saat ia lewat.
- **Kamar.** Dekatkan tumpukan buku dan kusen ke lensa. Pakai bilah lantai untuk membaca arah ruang dan tirai gelap untuk mempersempit bukaan. Beri cahaya biru dari jendela dan pantulan hangat terbatas di meja. Gunakan warna kulit yang tetap terbaca di kedua sisi.

| Bidang [roomlight.py](../scripts/sinners-voice/scene2/Cut06/roomlight.py) | Faktor gerak | Yang diperiksa |
| --- | --- | --- |
| Loteng dan jam | 0,72 | Jam tertahan di belakang bahu. |
| Lemari, ranjang dan meja | 0,93 | Lampu dan cahaya di meja tetap searah. |
| Tokoh dan lantai | 1,00 | Telapak bertemu karpet. |
| Debu | 1,24 | Butiran makin jelas ketika memasuki berkas. |
| Kusen dan benda dekat | 1,40 | Tepi melintas lebih cepat dengan fokus lebih lunak. |

## 3. Dunia yang berganti saat berlari

| Hujan | Kota | Pasang | Gerhana |
| --- | --- | --- | --- |
| ![Lorong hujan](../assets/sinners-voice/f1961.jpg) | ![Kota merah](../assets/sinners-voice/f2076.jpg) | ![Gitar di dunia biru](../assets/sinners-voice/f2098.jpg) | ![Gerhana dengan not](../assets/sinners-voice/f2238.jpg) |

[scenery.py](../scripts/sinners-voice/scene4/Cut05/scenery.py) menyimpan ruang dan posisi benda. [worlds.py](../scripts/sinners-voice/scene4/Cut05/worlds.py) menyusun langit, lingkungan jauh, jalan, blur gerak, tokoh, bidang jalan depan, bayangan kontak dan elemen dekat. Ujung kebun, bunga putih dan matahari memiliki posisi dunia sendiri. Simpan radius matahari terhadap bukit agar tidak melonjak ketika kamera mendekat.

**Gitar dan not yang punya ketebalan.** [airband.py](../scripts/sinners-voice/scene4/Cut05/airband.py) mengambil masker alfa instrumen dan bentuk dari item `Sheet Music: Piano Note`. Satukan baris piksel yang terhubung menjadi bidang depan dan belakang. Buat sisi hanya pada perbatasan piksel solid dan transparan. Pertahankan koordinat tekstur permukaan untuk detail fret. Putar benda dengan matriks tiga sumbu dan uji kedalaman agar belakang gitar menutup bagian yang tepat.

| f2088 | f2090 | f2091 | f2092 | f2094 |
| --- | --- | --- | --- | --- |
| ![Awal kota](../assets/sinners-voice/f2088.jpg) | ![Gitar masuk](../assets/sinners-voice/f2090.jpg) | ![Gitar menutupi wajah](../assets/sinners-voice/f2091.jpg) | ![Dunia baru mulai terbuka](../assets/sinners-voice/f2092.jpg) | ![Lari berlanjut](../assets/sinners-voice/f2094.jpg) |

**Pindah latar di balik benda.** [splice.py](../scripts/sinners-voice/scene4/Cut05/splice.py) merender kedua dunia pada frame dan proyeksi kamera yang sama. [slide.glsl](../scripts/sinners-voice/scene4/Cut05/slide.glsl) memindahkan batas di belakang gitar atau tiang. Bila kilas balik sudah melintasi batas dunia, lewati objek penyapu. Fungsi `silver()` memberi ingatan warna kertas hangat, campuran abu-abu 81% dan pendar di tepi. Pertahankan pupil dan senar sebagai detail gelap.

**Guncangan.** [chart.py](../scripts/sinners-voice/scene4/Cut05/chart.py) mengaitkan gerak naik turun dengan siklus lima frame. Variasikan ayunan samping mengikuti kaki yang menapak, lalu kurangi amplitudo mendekati jatuh. [pan.glsl](../scripts/sinners-voice/scene4/Cut05/pan.glsl) membaca 13 sampel di sepanjang arah gerak dan mencampur 67% hasilnya ke latar sebelum karakter digambar. Periksa ketajaman mata pada close-up.

## 4. Monitor, gitar dan judul

| Monitor terkunci | Gitar dan bunga | Judul |
| --- | --- | --- |
| ![Monitor rumah sakit](../assets/sinners-voice/f2674.jpg) | ![Bunga di atas senar](../assets/sinners-voice/f2716.jpg) | ![Sudut lebar akhir](../assets/sinners-voice/f2912.jpg) |

[hospital.py](../scripts/sinners-voice/scene5/Cut06/hospital.py) menyusun ubin rumah sakit, logam, jendela, kain dan rangka ranjang dari atlas. Lengkapi garis ECG hingga ke tepi bukaan. Kunci bingkai monitor selama 57 frame. Sesudahnya, arahkan kamera ke (720, 656) di dunia, proyeksikan ke pusat layar (720, 540), lalu mundurkan kamera dengan laju konstan di ruang dunia.

Tambahkan getaran kecil pada sumbu kamera secara terpisah. Ambil lima sampel waktu di −0,24, −0,12, 0, +0,12 dan +0,24 frame. Gabungkan cahaya linear sebelum grain dan tulisan. [window.glsl](../scripts/sinners-voice/scene5/Cut06/window.glsl) menautkan sinar dan flare ke kamera. [match.py](../scripts/sinners-voice/scene5/Cut06/match.py) meletakkan judul di layar setelah penggabungan sampel agar tulisan tetap di tengah.

**Uji hasil ekspor.** [motion_check.py](../scripts/sinners-voice/scene5/Cut06/motion_check.py) membandingkan titik dunia pada jalur kamera stabil dan jalur dengan getaran. [check.py](../scripts/sinners-voice/scene5/Cut06/check.py) memeriksa tiga bidang bingkai monitor, 30 frame hitam dan pertambahan area tinta. Untuk memeriksa tampilan film, lihat [post.glsl](../scripts/sinners-voice/scene1/Concert12/post.glsl) dan [spill.glsl](../scripts/sinners-voice/scene1/Concert12/spill.glsl). Pendar mengikuti bagian terang. Grain berubah setiap eksposur setelah kurva warna.
