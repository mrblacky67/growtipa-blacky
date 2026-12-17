# Studi kamera Daren

[Standar produksi](../../references/daren-local-study.md) · [Laporan interaktif](../../assets/daren/studi-daren.html) · [Rig Depth](../depth18/)

Unduh HTML lewat **Download raw file**, lalu buka di browser. Berkas ini menyertakan 15 adegan, 13 pasang sampel potret, grafik luma, 1.320 pratinjau dan penggeser simulasi. Tombol YouTube membuka sumber pada detik terdekat sebelumnya. Nomor frame di laporan dihitung dari nol.

## Periksa hasil dari data yang tersimpan

Jalankan dari folder ini dengan Python 3.10 atau lebih baru. Perintah berikut menggunakan CSV di [data](data/) dan rig Depth di repo. Video asli tidak diperlukan.

```sh
python -m pip install -r requirements.txt
python summarize.py
python diagnose.py
python build.py --output preview.html
```

- `summarize.py` mencetak jumlah jendela valid, total, persentase yang lolos, P50 dan P90 untuk perpindahan pusat (% lebar), rotasi absolut (°) dan perubahan skala absolut (100 × log skala), lalu persentase perpindahan di bawah 0,15% lebar. Waktu potongan GT ditambah 50 detik untuk mencocokkan sumber.
- `diagnose.py` menampilkan panjang lintasan, jarak lurus dan rasionya. Baris `True` memakai 13 sampel yang lolos korelasi tanpa interpolasi. Baris `False` memakai jendela waktu alternatif dengan interpolasi. Hasil `gain` menguji amplitudo genggam saja. Kontrol di laporan bisa menambahkan gerak searah.
- `build.py` menyusun ulang HTML dari templat, JavaScript dan data yang sudah disematkan di laporan. Hanya langkah ini yang cukup memakai pustaka standar Python.

## Isi data

| ID | Sumber |
| --- | --- |
| 0–3 | My Broken Mariko, Sakamoto Days, After God, Blue Archive |
| 4–6 | Blue Lock, Jujutsu Kaisen, Gokurakugai |
| 7–8 | After the Bell GT versi Depth 18 fps dan Handheld 18 fps |

`sourceN.json` berisi identitas, laju gambar, jumlah frame dan interval pratinjau. `metricsN.csv` mencatat setiap frame di 480 × 270. Abaikan pasangan gagal saat `reliable` bernilai 0. `anchor*.csv` berisi koordinat relatif pada lebar 480 dan skor korelasi NCC. Abaikan skor ≤ 0,73. `skyline.csv` memakai titik kiri atas dan skala tiga area pada lebar 960. Koordinat positif mengarah ke kanan dan bawah. [Metode dan batas pengukuran](../../references/daren-local-study.md#cara-mengukur-ulang) menjelaskan perbedaan antara gerak gambar dan sudut kamera.

## Ukur ulang dari video milik sendiri

Langkah ini opsional. Gunakan tujuh MP4 yang sama dengan ID YouTube di nama file, master GT Depth 18 fps dan, bila ada, master Handheld 18 fps. Waktu dan koordinat sampel mengacu pada potongan tersebut. Jalankan di folder kerja kosong di luar repo. Contoh PowerShell berikut memakai variabel lingkungan yang berisi lokasi skrip, direktori tujuh video dan file master.

```powershell
python "$env:DAREN_SCRIPTS/measure.py" "$env:DAREN_VIDEOS" "$env:GT_DEPTH"
python "$env:DAREN_SCRIPTS/anchors.py"
python "$env:DAREN_SCRIPTS/skyline.py"
python "$env:DAREN_SCRIPTS/evidence.py"
python "$env:DAREN_SCRIPTS/build.py" --from-study . --output studi-daren.html
```

Tambahkan `--handheld "$env:GT_HANDHELD"` saat menjalankan `measure.py` untuk menyertakan versi terdahulu. Simpan MP4 dan `videos.local.json` di komputer sendiri. Berkas lokal itu hanya digunakan untuk menemukan video saat pengukuran.
