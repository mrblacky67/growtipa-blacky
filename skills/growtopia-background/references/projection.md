# Proyeksi dan pemeriksaan tepi

[Skill](../SKILL.md) · [Showcase](showcase.md) · [Demo offline](room.html) · [Kalkulator Python](../scripts/coverage.py)

## Menyiapkan kamera

Pada set 3D, ubah posisi dunia menjadi koordinat kamera terlebih dahulu. Dengan Z positif ke depan, Y ke atas dan piksel dihitung dari sudut kiri atas, proyeksikan `x = ox + fX/Z` dan `y = oy − fY/Z`. Satu unit di kedalaman Z besarnya `f/Z` piksel. Simpan titik kaki di dunia. Proyeksikan sepatu, pantulan dan pangkal bayangan dari titik ini. Saat melakukan dolly, biarkan proyeksi mengubah skala avatar.

Untuk kartu datar yang menghadap kamera, ukur `d = Z_acuan / Z_bidang`. Pada kedalaman acuan, d bernilai 1. Bila kamera bergeser T ke kanan sambil mengunci bidang acuan dan tanpa zoom, pergeseran horizontal gambar adalah `(1 − d) × T`. Benda jauh tampak bergeser ke kanan relatif terhadap subjek. Tanda akan berubah jika kameranya bergerak ke kiri. Abaikan gerak angin, rambut dan partikel ketika mengukur.

## Kamar dalam delapan tekstur

Kartu 560 × 420 mengelilingi area 480 × 360 dengan sisa 40 unit di kiri dan kanan serta 30 di atas dan bawah. Satu unit set menghasilkan tiga piksel pada master 1440 × 1080. Urutan komposit dari belakang mengikuti `attic → clock → boards → storage → bed → desk → loose → tokoh → jamb`. Gambar lantai sebelum kaki perabot. Letakkan cahaya lampu di koordinat meja.

| Kelompok | Tekstur | d | Geser pada T = +80 | Piksel master |
| --- | --- | ---: | ---: | ---: |
| Dinding | attic, clock | 0,72 | +22,4 | +67,2 |
| Perabot | storage, bed, desk | 0,93 | +5,6 | +16,8 |
| Pijakan | boards, loose | 1,00 | 0 | 0 |
| Depan | jamb | 1,40 | −32 | −96 |

Pada T = +115, kusen bergerak 46 unit ke kiri. Di kanan ada 6 unit atau 18 piksel master yang belum tersedia. Untuk gerak simetris ±115, tambah setidaknya 6 unit pada kedua sisi kusen atau kurangi perpindahan lateral hingga ±100. Tambahkan cadangan terpisah untuk blur.

## Mengukur set lain

Jalankan dari direktori skill dengan Python 3.9 atau lebih baru. Kalkulator memakai pustaka standar Python. Perintah pertama menguji contoh kamar. Perintah kedua sengaja memperlihatkan peringatan kusen.

```sh
python -B scripts/coverage.py
python -B scripts/coverage.py --truck -115 0 115
```

Gunakan `--size` untuk lebar dan tinggi gambar aktif, `--bleed` untuk cadangan per sisi X dan Y, `--depths` untuk nilai d tiap bidang. Semua panjang memakai satuan gambar aktif pada zoom 1. Nilai `--pad` menambah ruang sampel di setiap sisi. Bila blur mencapai 12 piksel pada master kamar, masukkan `--pad 4`.

Untuk kamera yang berubah sepanjang shot, simpan lintasannya di `gerak.json`. Satu baris berisi `[pan_x, pan_y, truck, lift, zoom, roll_derajat]`. Posisi x dan y relatif terhadap pusat set, positif ke kanan dan ke bawah. Roll positif searah jarum jam. Contoh tiga sampel berikut menunjukkan format input.

```json
[
  [0, 0, -32, 0, 1, 0],
  [5, -3, 24, 4, 1.08, 1.5],
  [8, 0, 60, 6, 1.14, 0]
]
```

```sh
python -B scripts/coverage.py --size 480 360 --bleed 40 30 --depths 0.72 0.93 1 1.4 --push 0.5 --pad 4 --path gerak.json
```

Sertakan semua sampel kamera, termasuk hentakan, overshoot dan subsampel shutter. Skrip menghitung kebutuhan maksimum per sisi di antara sampel yang diberikan. Kode keluar 0 berarti cukup, 1 berarti ada tepi terbuka, 2 berarti masukan tidak valid. Hasil berlaku untuk persegi panjang kartu terpusat. Lubang transparan, tepi blur internal dan geometri miring masih perlu dilihat di komposit.

**Rumus rig kamar.** Nilai `push` dari 0 hingga 1 membagi kontribusi zoom optik dan dolly. Untuk zoom z, hitung `q = push × (1 − 1/z)`, kemudian skala bidang `m = z(1 − q)/(1 − qd)`. Pusat kamera bidang bergeser sebesar `(truck, lift) × (d − z/m)` dari titik bidik. Putar balik empat sudut bingkai dan bagi dengan m untuk mencari area sumber yang dibutuhkan. Jika `1 − qd ≤ 0`, posisi kamera mencapai atau melewati kartu. Atur ulang kedalamannya.

## Diagnosis per shot

| Yang terlihat | Tes pembeda | Perbaikan |
| --- | --- | --- |
| Avatar membesar sendiri | Ukur tinggi pintu dan kepala di kedalaman yang sama pada dua frame | Hilangkan pengali skala kedua pada rig tokoh. Pakai satu lensa. |
| Tumit melayang | Bekukan pose saat kaki menapak. Ikuti satu sambungan papan tepat di bawahnya | Kunci pangkal sepatu dan bayang kontak pada koordinat lantai sampai tumit terangkat. |
| Latar hilang di belakang tiang | Matikan kabut dan foreground pada posisi kamera ekstrem | Isi sisi belakang penghalang. Perpanjang tekstur di sisi yang terbuka. |
| Kabel berhenti di udara | Tampilkan titik isolator sebelum mengubah kemiringan tiang | Putar kedua ujung bersama tiang masing-masing. Sisakan lengkung di tengah dan bentang ke luar layar. |
| Garis gelap atau batas kotak saat fokus berubah | Periksa alpha dan warna di tepi pada latar terang | Kalikan RGB dengan alpha sebelum filter. Beri padding pada seluruh kelompok objek. |
| Gedung menempel pada langit | Lihat siluet dalam skala kecil tanpa bloom | Pisahkan sisi terang dan teduh, variasikan kedalaman kabut dan tempatkan pantulan sesuai sumber. |
| Cut membuat tokoh mundur | Bandingkan tiga frame di kedua sisi cut dengan penanda jalan yang sama | Pertahankan fase langkah dan koordinat dunia. Jika perlu, tutupi batas dua latar dengan benda yang benar-benar melintas. |
| Kilau keluar ke bar hitam | Lihat frame paling terang sesudah enkode | Gabungkan bloom, flare dan gerak pada gambar aktif. Tambahkan bar setelahnya. |
