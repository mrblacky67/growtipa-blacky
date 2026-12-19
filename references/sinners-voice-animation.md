# Sinner’s Voice · Gerak karakter dan kontak

[Film dan penyuntingan](sinners-voice.md) · [Latar dan pencahayaan](sinners-voice-backgrounds.md) · [Menjalankan skrip](../scripts/sinners-voice/)

Untuk mengulang gerakan, mulai dari satu titik yang harus tetap tepat. Pada gitar titiknya adalah senar. Saat berjalan titiknya ada di sol sepatu. Saat berpindah antara panggung dan kamar titiknya ada di layar. Angka pose di bawah memakai **frame lokal tiap adegan**, sedangkan nama file gambar mengikuti master.

| Penonton | Pemain | Latihan |
| --- | --- | --- |
| ![Rushia melihat panggung dari kerumunan](../assets/sinners-voice/f0599.jpg) | ![Tangan gitaris listrik](../assets/sinners-voice/f0353.jpg) | ![Titik petik dan fret akustik](../assets/sinners-voice/f1100.jpg) |

## 1. Susun tubuh di ukuran sprite

- [source.py](../scripts/sinners-voice/scene1/Concert12/source.py) membaca atlas di ukuran piksel GT. [cast.py](../scripts/sinners-voice/scene1/Concert12/cast.py) memisahkan pakaian, bagian belakang rambut, wajah, poni, dan lengan. Pertahankan pusat kepala saat berganti ekspresi. Di `locks()` garis mata mulai di y = 20. Atur offset per item, lalu lihat lagi dalam posisi menunduk dan menoleh.
- Untuk tampak belakang, gunakan `jacket_back()` dan `reverse_cut()`. Isi rambut hingga tengkuk, pertahankan sisi yang panjang, tutup bukaan wajah dan gunakan punggung pakaian. Letakkan tangan di belakang badan. Saat Rushia bergerak, kepala dan bahu berputar pada pusat terpisah. Panjangkan pola syal hanya sampai menutup celah di bawah rahang.
- Di [audience.py](../scripts/sinners-voice/scene1/Concert12/audience.py), sisakan garis pandang antarkepala penonton. Variasikan tinggi dan fase badan. Periksa siluet Rushia saat semua lampu panggung dinyalakan.

## 2. Pisahkan aksen suara, mata dan rahang

Pada 185 BPM dan 15 fps, jarak ketukan sekitar 4,865 frame. Untuk ketukan ke-`n` gunakan `round(frame_awal + n × 60 × fps / BPM)`. Membulatkan setiap interval menjadi lima frame akan membuat sentuhan pick makin terlambat.

[direction.py](../scripts/sinners-voice/scene1/Concert12/direction.py) memberi waktu tersendiri untuk napas, serangan vokal, vokal panjang dan pelepasan. `avatar()` mengubah bukaan bibir vokalis lewat sel GT 16–19 tanpa mengharuskan kelopak berkedip. Biarkan anggota band lain berekspresi netral. Periksa mulut pada awal shot serta saat mikrofon melintas.

Di reaksi penonton, bandingkan f264 dengan f274. Buka mata lebih dahulu lalu naikkan dagu. Pada f725–733 biarkan mata tertutup melewati pergantian suasana f727. Tatapan berikutnya bergeser pada f748–752. Pemisahan itu memberi waktu untuk membaca reaksi.

## 3. Ikat kedua tangan pada instrumen

1. [fretwork.py](../scripts/sinners-voice/scene1/Concert12/fretwork.py) menentukan garis senar dari gambar gitar sebelum diputar. Catat batas ujung fretboard, posisi grip, sudut pergelangan dan titik pick dalam ruang lokal gitar.
2. Tempatkan ujung pick di senar saat aksen. Lepas sedikit tekanan pada tangan fret, pindahkan grip, lalu tekan lagi sebelum aksen berikutnya. Posisi fret di film ini mengarahkan gerak visual dan belum ditranskripsi dari lagu.
3. Dalam [guitar_hands()](../scripts/sinners-voice/scene1/Concert12/perform.py), proyeksikan penanda dengan transformasi yang sama seperti instrumen. Gambar lengan di belakang leher gitar, tangan menggenggam di tepi dan detail senar di bagian yang perlu menutup ibu jari. Hubungkan manset ke bahu tanpa meregangkan kepalan. Periksa kedua arah sprite.
4. Untuk mikrofon, pertahankan ukuran kepalan walaupun gagangnya mendekati bahu. Untuk drum, `rollstick()` mengatur dua waktu kontak terpisah dengan panjang stik tetap. Gunakan [backline.py](../scripts/sinners-voice/scene1/Concert12/backline.py) untuk letak shell, rim dan simbal.
5. Jalankan [check_hands.py](../scripts/sinners-voice/scene1/Concert12/check_hands.py) dan [blocking.py](../scripts/sinners-voice/scene1/Concert12/blocking.py) dari folder konser. Pengujian memeriksa 408 pose gitar dan 238 pose bas, termasuk jarak ke kepala gitar, sentuhan anggota rig, serta titik petik. Tinjau f209–218 dan f428–466 dalam kecepatan normal juga.

## 4. Pijakan saat menyeret gitar

| Pintu, f31 lokal | Kamar, f61 lokal |
| --- | --- |
| ![Gitar terseret saat Rushia lewat di balik pintu](../assets/sinners-voice/f0871.jpg) | ![Rushia di kamar dengan gitar](../assets/sinners-voice/f0901.jpg) |

[walk.py](../scripts/sinners-voice/scene2/Cut06/walk.py) memakai sampel langkah 28–64 dari [studi langkah Anderson](../scripts/sinners-voice/scene2/Cut06/rehearse.mjs). Sepatu tetap kaku. Ambil potongan kain dari pakaian untuk menghubungkan mata kaki ke bawah rok. Pisahkan tepi rok dari sprite sepatu agar rok tidak ikut terangkat setiap kali kaki berayun.

Untuk sepatu persegi panjang yang berputar pada pusatnya, jarak vertikal ke titik terendah adalah `(lebar × |sin θ| + tinggi × |cos θ|) / 2`. Kurangi dari koordinat lantai, lalu kurangi tinggi angkat. Saat sol menapak, koordinat dunia telapak harus tetap walaupun panggul maju. [check_steps.py](../scripts/sinners-voice/scene2/Cut06/check_steps.py) menguji 50 pose dan 100 kaki dengan masker piksel untuk mendeteksi celah kain.

## 5. Lari, ingatan dan tersandung

| f2026 | f2027 | f2038 | f2039 |
| --- | --- | --- | --- |
| ![Lari di kota](../assets/sinners-voice/f2026.jpg) | ![Ingatan panggung](../assets/sinners-voice/f2027.jpg) | ![Ingatan sampai close-up gitaris](../assets/sinners-voice/f2038.jpg) | ![Lari di dunia berikutnya](../assets/sinners-voice/f2039.jpg) |

[chart.py](../scripts/sinners-voice/scene4/Cut05/chart.py) menyimpan titik awal, panjang, nomor adegan dan frame sumber setiap kilas balik. Contohnya `(137, 12, 1, 343)` memutar f343–354 konser sampai wajah gitaris terlihat. Setelahnya, tampilkan dunia yang sudah baru. Lanjutkan fase lari berdasarkan waktu yang berlalu.

[kinetic.py](../scripts/sinners-voice/scene4/Cut05/kinetic.py) memberi jarak lima frame antara pijakan kaki berlawanan. Urutannya kontak, menerima berat badan, melewati kaki tumpu, bertolak dan melayang. Gerak tanah mengikuti `position(k)`. Rambut menapak pada pivot kepala, ujungnya menyusul. Setiap lengan memakai **satu sprite 6 × 10** yang diputar di bahu. Fase ayunan kedua tangan berbeda setengah putaran.

| Fase lari | Langkah terakhir |
| --- | --- |
| ![Ayunan tangan di antara bunga](../assets/sinners-voice/f2435.jpg) | ![Bahu mengikuti tubuh sebelum jatuh](../assets/sinners-voice/f2622.jpg) |

[Pose akhir](../scripts/sinners-voice/scene4/Cut06/kinetic.py) mengambil alih di f713. Mulai f723, selesaikan ayunan dan turunkan tangan di sisi jaket. Ujung sepatu tersangkut pada f726. Bahu mengikuti kemiringan badan, lalu kedua tangan mengarah diagonal sampai f732. Potong ke hitam sebelum benturan. [continuity.py](../scripts/sinners-voice/scene4/Cut05/continuity.py) menguji pijakan pada lintasan dasar. [check.py](../scripts/sinners-voice/scene5/Cut06/check.py) membandingkan pose akhir dalam hasil ekspor.
