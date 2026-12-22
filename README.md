# growtopia-blacky

**Growtopia MV & animation** · Panduan produksi untuk Codex dan Claude

![After the Bell, tatapan di bawah meteor](assets/after-the-bell/f493.jpg)

[Studi kamera](references/daren-local-study.md) · [Background](references/backgrounds.md) · [Karakter](references/characters.md) · [Galeri](references/gallery.md) · [Kode kamera](scripts/depth18/)

Gunakan item dan sprite asli GT untuk tokoh, properti dan lokasi. Bangun kedalaman dengan perspektif, cahaya dan jarak antarlapisan. Tentukan dulu apa yang perlu dilihat penonton, lalu rancang gerak kamera untuk mempertahankan perhatian itu.

## Growtopia Background · Membuat set 2,5D

[Skill khusus latar](skills/growtopia-background/SKILL.md) · [Showcase 14 gambar](skills/growtopia-background/references/showcase.md) · [Demo interaktif](skills/growtopia-background/references/room.html) · [Uji tepi kamera](skills/growtopia-background/references/projection.md)

[![Taman bermain kosong dengan bianglala dan kios hadiah](skills/growtopia-background/assets/midway.jpg)](skills/growtopia-background/references/showcase.md)

| Pesisir tanpa tokoh | Pesisir dengan tokoh |
| --- | --- |
| [![Pagar dan tiang di bawah gerhana](skills/growtopia-background/assets/coast.jpg)](skills/growtopia-background/assets/coast.jpg) | [![Langkah di depan pagar](skills/growtopia-background/assets/coast-cast.jpg)](skills/growtopia-background/assets/coast-cast.jpg) |

Lihat cara memisahkan jarak gedung, menambatkan kabel pada tiang dan menempatkan pantulan. Di [kamar Rushia](skills/growtopia-background/references/room.html), pilih **Download raw file** lalu buka HTML di browser. Geser kamera, matikan lampu, dan sembunyikan kusen untuk melihat lapisan di belakangnya. Demo berjalan offline.

Skill utama sudah menautkan panduan ini. Untuk memakai `$growtopia-background` secara terpisah, salin folder [skills/growtopia-background](skills/growtopia-background/) ke `~/.codex/skills/growtopia-background`. Galeri, demo dan kalkulator ikut tersalin. Untuk membangun set baru, gunakan koleksi GT di [instalasi utama](#instalasi-dan-aset-growtopia) atau arahkan `GT_PNG` ke koleksi sendiri.

## Lonely Fight

**1920 × 1080 · 12 fps · 05:45**

[![Lonely Fight, langkah di bawah gerhana saat kota terbakar](assets/lonely-fight/f3376.jpg)](references/lonely-fight.md)

[Thumbnail asli](assets/lonely-fight/f3376.jpg) · [Deskripsi, disclaimer dan kredit musik](assets/lonely-fight/description.txt) · [Catatan transisi](references/lonely-fight.md)

## Sinner’s Voice · Film lima adegan

**1440 × 1080 · 4:3 · 15 fps · 2.923 frame · 03:14,867**

[![Rushia berlari di antara not dan gitar, frame asli 2191](assets/sinners-voice/f2191.png)](references/sinners-voice.md)

[Alur produksi dan audio](references/sinners-voice.md) · [Rig, tangan dan langkah](references/sinners-voice-animation.md) · [Background, kamera dan lighting](references/sinners-voice-backgrounds.md) · [Kode dan cara render](scripts/sinners-voice/)

Ikuti satu petikan gitar dari konser ke kamar Rushia. Bandingkan dua frame berurutan saat gitar menghilang, lihat perubahan dunia di balik gitar yang melintas, lalu periksa bagaimana kamera menjauh dari bunga tanpa menggeser judul.

| Konser | Kamar | Bunga dan suara | Lari | Ranjang kosong |
| --- | --- | --- | --- | --- |
| ![Konser](assets/sinners-voice/f0051.jpg) | ![Kamar](assets/sinners-voice/f0901.jpg) | ![Waveform](assets/sinners-voice/f1375.jpg) | ![Gerhana](assets/sinners-voice/f2238.jpg) | ![Judul](assets/sinners-voice/f2912.jpg) |

## Kamera Daren · 7 video dan 15 adegan

[Standar kamera, parallax dan cahaya](references/daren-local-study.md) · [Laporan interaktif](assets/daren/studi-daren.html) · [Data dan skrip](scripts/daren/)

Buka [berkas HTML](assets/daren/studi-daren.html) di GitHub, pilih **Download raw file**, lalu buka hasil unduhan di browser. Seluruh grafik dan 1.320 pratinjau dapat dilihat offline. Tautan ke video asli memerlukan internet.

| Lintasan mata selama dua detik | Parallax pada tiga gedung |
| --- | --- |
| [![Perbandingan jalur mata antara Blue Archive dan After the Bell](assets/daren/mata.png)](references/daren-local-study.md) | [![Penanda gedung dekat dan jauh pada cuplikan Sakamoto Days](assets/daren/adegan.png)](scripts/daren/) |

Pada potret penutup, titik mata di referensi menempuh 35,7 px dan berakhir 31,9 px dari awal. Di GT, jalurnya sepanjang 57,4 px dan jarak akhirnya 10,8 px. Gunakan penggeser untuk menguji gerak searah dengan amplitudo genggam yang berbeda. Garis biru menunjukkan simulasi untuk satu potret. Gambar GT tetap dari render Depth yang sudah ada.

## After the Bell · Depth

**1920 × 1080 · 18 fps · 613 frame · 37 bagian**

| Jatuh di antara gedung | Pesawat melintas |
| --- | --- |
| ![Kota dan bidang dekat](assets/after-the-bell/f040.jpg) | ![Tokoh di jembatan](assets/after-the-bell/f199.jpg) |
| **Kelas malam** | **Kelas sore** |
| ![Dua tokoh dan pesawat](assets/after-the-bell/f227.jpg) | ![Kamera film dan cangkir](assets/after-the-bell/f268.jpg) |
| **Pantulan di danau** | **Potret penutup** |
| ![Tokoh melihat pesawat](assets/after-the-bell/f365.jpg) | ![Potret dan meteor](assets/after-the-bell/f538.jpg) |

[18 contoh bertanda waktu dari tiga video Daren](references/daren-camera.md) membahas shake, akselerasi, jeda, fokus dan parallax. [Rig Depth](scripts/depth18/) memisahkan gerak lensa, gerak tangan operator dan dorongan saat kontak.

### Background dan karakter

| [12 latar](references/backgrounds.md) | [8 avatar](references/characters.md) |
| --- | --- |
| [![Latar tanpa tokoh](assets/after-the-bell/backgrounds.jpg)](references/backgrounds.md) | [![Rambut, aksesori dan kostum](assets/after-the-bell/cast.png)](references/characters.md) |

## Organ Piano GT · POV

![Dua tangan GT di atas tuts piano](assets/piano/hands.jpg)

Perhatikan hubungan pergelangan, bayangan tangan dan tuts. [Lihat urutan gerak](assets/piano/sequence.jpg).

## Midnight Heist · Refrain

| Aula jam | Kartu pemeran |
| --- | --- |
| ![Sepuluh avatar dan bayang kontak](assets/refrain/hall.jpg) | ![Kostum dan kartu tokoh](assets/refrain/card.jpg) |

[Urutan shot](assets/refrain/sequence.jpg) · [Panduan remake MV](references/refrain.md) · [Skrip render](scripts/refrain/)

## Instalasi dan aset Growtopia

Untuk memasang skill di Codex, jalankan perintah ini dari terminal.

```sh
git clone --depth 1 https://github.com/mrblacky67/growtipa-blacky.git "$HOME/.codex/skills/growtopia-blacky"
```

Untuk Claude, ganti `.codex` dengan `.claude`. Jika memakai ZIP, salin seluruh isi folder hasil ekstraksi ke folder skill. Pastikan [SKILL.md](SKILL.md), `assets`, `scripts` dan `references` berada di tingkat yang sama.

[Koleksi GT](assets/Growtopia_Extracted_PNG/) berisi 24.595 PNG (sekitar 370 MB). Semua gambar ikut terpasang langsung melalui Git atau ZIP. Tidak perlu Git LFS atau unduhan tambahan untuk sprite.

- [Indeks item](assets/Growtopia_Extracted_PNG/items_index.json) memuat 11.870 item dan seed. Gabungkan `output_png` dengan folder `Growtopia_Extracted_PNG`.
- [Indeks animasi](assets/Growtopia_Extracted_PNG/06_animated_frames/animation_index.json) memuat 1.957 entri dan 10.828 frame. Gabungkan `folder` dengan folder yang sama. Gunakan `playback_sequence` untuk urutan frame.
- [Atlas karakter](assets/Growtopia_Extracted_PNG/01_all_rttex_png/game/) dan [latar](assets/Growtopia_Extracted_PNG/05_backgrounds_weather_and_scenes/) tersedia untuk rig dan set.

Jalankan `python -B scripts/check_assets.py` dari folder skill untuk memeriksa instalasi. Skrip produksi memakai aset bawaan secara otomatis. Jika skrip disalin ke luar folder skill, arahkan `GT_PNG` ke jalur absolut koleksi ini.

## Pemakaian

1. Periksa brief dan format proyek. Jika rasio atau resolusi belum jelas, tanyakan hanya yang belum dipilih sebelum membuat set atau tes. Tawarkan anamorphic (sekitar 2,39:1), 4:3, atau 16:9 normal dan ikuti resolusi pilihan pengguna. Untuk MV sejenis *After the Bell*, gunakan 18 fps. Contoh *Refrain* dan *Organ Piano GT* menggunakan 24 fps. Pertahankan waktu aksi dan sinkronisasi audio saat mengganti laju gambar.
2. Tinjau [contoh visual](references/gallery.md), susun pemeran dan lokasi baru, lalu uji satu shot tenang dan satu shot aktif.
3. Periksa [suara](references/audio.md), [render](references/render.md) dan [thumbnail](references/thumbnail.md). Video, rekaman sumber dan pustaka SFX tetap di proyek lokal.
4. Tunjukkan hasil dan tanyakan apakah pengguna ingin langsung push ke Git atau memperbaiki sesuatu dahulu.
