# Kamera After the Bell · Depth 18 fps

Keempat file ini berisi jalur kamera dan pemeriksaan numerik yang digunakan dalam versi Depth. Bisa diuji tanpa GPU, sprite, audio atau video sumber. Renderer lengkap beserta aset proyek tetap lokal.

- [camera.py](camera.py) menyimpan 37 interval dan kurva lensa. Waktu memakai 24 tick per detik agar cocok dengan potongan audio.
- [handheld.py](handheld.py) memetakan 613 frame pada 18 fps ke titik tengah paparan. `LEVELS` mengatur kuatnya gerak dasar. `KICKS` memberi satu dorongan singkat dan koreksi. Fase gerak dasar terus berjalan melewati cut.
- [perspective.py](perspective.py) memproyeksikan kartu sprite pada jarak yang berbeda. `TRAVEL` menyimpan jarak X, jarak Y, fase kecepatan puncak dan porsi perubahan skala dari dorongan kamera. Untuk shot baru, sesuaikan titik perhatian, panjang shot dan arah datangnya gerak.
- [check_handheld.py](check_handheld.py) memeriksa cakupan setiap interval, batas pergeseran, rotasi dan ruang tepi di 12 kedalaman. Uji bidang penuh 1600 × 900 ini perlu dilengkapi pemeriksaan visual untuk objek yang dipotong atau transparan.

## Uji

Jalankan dari folder ini dengan Python 3.12 dan NumPy. Dengan uv, gunakan `uv run --no-project --python 3.12 --with numpy python check_handheld.py`. Bila NumPy sudah terpasang, cukup `python check_handheld.py`.

## Memakai proyeksi

```python
import camera, handheld, perspective

t = handheld.clock(268)
v = perspective.view(t, camera.CUTS, camera.lens(t), handheld.offset(t))
for d in (0.295, 0.735, 1, 1.41):
    print(d, v.point(600, 337.5, d))
```

Bidang kerja berukuran 1200 × 675. Kalikan koordinat dengan 1,6 saat menempatkan hasil pada master 1920 × 1080. Untuk menggambar sprite, ambil `cx, cy, skala, sudut = v.plane(d)`. Letakkan pusat sprite melalui `v.point(x, y, d)`, kalikan ukuran dengan skala dan tambahkan sudut dalam radian. Terapkan gerak tangan operator sekali melalui `view`. Gunakan bidang yang sama untuk kaki karakter, permukaan tanah tepat di bawahnya dan bayangan kontak. Gambar penanda layar setelah efek lensa.

Pada jarak Z, `d = 1/Z`. Pergeseran sepanjang sumbu pandang sebesar q mengubah jarak menjadi Z − q. Faktor skala bidang menjadi `zoom × (1 − q) / (1 − d × q)`. Pergeseran pusat proyeksi mempertahankan posisi bidang d = 1 saat kamera melintas menyamping. `d = 0` dikhususkan bagi antarmuka. Periksa posisi semua kartu sebelum kamera mencapai jarak terdekat.

[Studi kamera dan contoh frame](../../references/daren-camera.md) · [Susunan latar](../../references/backgrounds.md)
