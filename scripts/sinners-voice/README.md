# Sinner’s Voice · Paket produksi Cut 07

[Alur film dan suara](../../references/sinners-voice.md) · [Gerak karakter](../../references/sinners-voice-animation.md) · [Set, kamera dan cahaya](../../references/sinners-voice-backgrounds.md) · [Frame asli 2191](../../assets/sinners-voice/f2191.png)

Paket ini memuat rig dan mesin gambar per adegan, shader, pembuat set, 40 lapisan PNG, penyuntingan, audio, [subtitle](Film/Cut07/VO%20-%20English.srt) serta [deskripsi dan kredit](Film/Cut07/Sinners%20Voice%20-%20YouTube%20Description.txt). Format proyek ini 1440 × 1080, 15 fps, 48 kHz stereo. Satu frame memuat 3.200 sampel per kanal.

Setiap cut menyimpan versi modul yang dipakai adegan itu. Misalnya, dua file `kinetic.py` pada Scene 4 memberi hasil yang berbeda saat Rushia jatuh. [produce.py](produce.py) menjalankan setiap langkah di proses Python terpisah supaya modul bernama sama tidak tertukar. Jalankan dari folder ini. Gunakan salinan kerja untuk eksperimen karena render menimpa hasil kerja dengan nama yang sama.

## Periksa checkout

```powershell
python -B produce.py check
```

Pemeriksaan di atas hanya memerlukan Python. Ia memeriksa sintaks, urutan skrip, set dan data pendukung. Untuk produksi, lingkungan yang diuji memakai Windows, Python 3.12, OpenGL 3.3 dan NVIDIA NVENC di RTX 5060 Laptop. Versi paket tersimpan di [requirements.txt](requirements.txt). FFmpeg disediakan oleh `imageio-ffmpeg`. Sejumlah skrip awal mendukung x264. Jalur penuh masih memerlukan NVENC.

```powershell
py -3.12 -m venv .venv
$py = (Resolve-Path .venv/Scripts/python.exe).Path
& $py -m pip install -r requirements.txt
$env:GT_SFX = 'D:/edit/asset/sfx/sfx'
$env:GT_FONTS = 'C:/Windows/Fonts'
& $py -B produce.py inputs
```

## Bahan yang disiapkan lokal

Gunakan jalur absolut untuk variabel lingkungan. Salin hanya bahan yang boleh dipakai. Folder `Audio` dapat dibuat di masing-masing cut. Video, rekaman dan fon perlu disiapkan terpisah.

| Lokasi | Isi |
| --- | --- |
| `GT_PNG` | `items_index.json` dan `01_all_rttex_png/game/` sudah ada di [koleksi bawaan](../../assets/Growtopia_Extracted_PNG/). Isi variabel ini hanya untuk memakai koleksi lain atau ketika memindahkan skrip ke luar repo. |
| `GT_FONTS` | `Montserrat-Regular.ttf` dan `Montserrat-Italic.ttf`. Utilitas pemeriksaan di Windows juga menggunakan Arial. |
| `scene1/Concert12/Audio/` | `mv_amb_crowd.wav`. Variabel `GT_CROWD` boleh menunjuk folder lain yang berisi berkas ini. |
| `scene2/Cut06/Audio/` | `black_kumizhi-dreamy-cinematic-riser-523158.mp3` |
| `scene3/Cut05/Audio/` | `Belle B.mp3` dan `Color-Hakubi.m4a`. Konser juga membaca lagu ini. |
| `scene4/Cut05/Audio/` | `Dareka.m4a`, salinan lagu penuh *Dareka no Kamisama ni Naritakatta* agar posisi 03:00 tetap benar. |
| `GT_SFX` | Pustaka efek lokal. Lihat pola nama di [inputs()](produce.py). Sediakan satu kecocokan per suara agar versi yang terambil konsisten. |

`inputs` memeriksa jalur dan pola nama. Hasil audio yang sama memerlukan rekaman sumber yang sama. Gunakan teks dan gambar dokumentasi untuk mempelajari teknik ketika sumber belum tersedia.

## Render per tahap

```powershell
& $py -B produce.py all
```

`all` menjalankan tujuh tahap di bawah dari atas ke bawah. Untuk mengulang satu tahap setelah mengubah skrip, gunakan misalnya `& $py -B produce.py room`. Jalankan ulang tahap sesudahnya yang memakai hasil tersebut.

| Tahap | Proses dan hasil |
| --- | --- |
| [concert](scene1/Concert12/) | Buat tiga stem, uji kontak dan blocking, render konser 825 frame. Simpan `Mix.wav` dan `Venue.wav` untuk adegan selanjutnya. |
| [room](scene2/Cut06/) | `concert.py` memotret ulang gitaris dan menyimpan `Study/anchors.json`. Uji langkah, susun akselerasi, render 450 frame. |
| [solo](scene3/Cut05/) | Buat empat stem dan video perantara 600 frame. VO visual definitif mengganti 300 frame pertama saat perakitan film. |
| [run](scene4/Cut05/) | Buat 60 gambar peralihan dengan rig Scene 3, campur musik, render kilas balik dan lari. [end.py](scene4/Cut06/end.py) mengambil 713 frame awal dan merender 20 frame pose jatuh terbaru. |
| [ward](scene5/Cut06/) | Render 300 frame, sambung sisa suara Scene 4, ekspor kaligrafi transparan, periksa monitor dan lintasan kamera. |
| [film](Film/Cut07/) | Buat waveform, bunga dan teks Inggris. Gabungkan delapan potongan gambar dengan tiga mix PCM, satu detik hening dan lima penanda bab. |
| [verify](Film/Cut07/verify.py) | Dekode master dan pratinjau. Periksa waktu, sampel di tiap potongan, subtitle, warna monokrom, sambungan batang dan arah api. |

**Hasil akhir** tersimpan di `Film/Cut07/Sinners Voice - Cut 07 EN.mp4`, `Sinners Voice - Preview EN.mp4` dan `VO - Bloom EN.mp4`. Output video dan audio diabaikan Git. [assemble.py](Film/Cut07/assemble.py) membangun film langsung dari berkas adegan tanpa meminta master film lama.

## Bangun ulang latar bila perlu

```powershell
& $py -B produce.py sets
```

Perintah ini menulis ulang tekstur di [bg](scene1/Concert12/bg/) dan [room](scene2/Cut06/room/). Tahap ini opsional karena PNG final ikut dalam repo. Scene 3 dan 4 membaca kembali latar tersebut. Periksa `git diff --stat` sebelum menyimpan perubahan pada set.

Sampel langkah pintu tersimpan di [stride.json](scene2/Cut06/Study/stride.json). Untuk meneliti ulang gerak, jalankan `node rehearse.mjs <folder-anderson-animation>` dari `scene2/Cut06` dengan salinan tepercaya [Anderson Animation oleh Walsiii](https://github.com/Walsiii/anderson-animation). Skrip memeriksa revisi `footwork.js` sebelum mengambil sampel. Node dan repo itu hanya diperlukan jika membuat ulang data langkah.
