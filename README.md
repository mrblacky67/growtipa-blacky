# growtopia-blacky

**Growtopia MV & animation** · Panduan produksi untuk Codex dan Claude

![After the Bell, tatapan di bawah meteor](assets/after-the-bell/f493.jpg)

[Studi kamera](references/daren-camera.md) · [Background](references/backgrounds.md) · [Karakter](references/characters.md) · [Galeri](references/gallery.md) · [Kode kamera](scripts/depth18/)

Gunakan item dan sprite asli GT untuk tokoh, properti dan lokasi. Bangun kedalaman dengan perspektif, cahaya dan jarak antarlapisan. Tentukan dulu apa yang perlu dilihat penonton, lalu rancang gerak kamera untuk mempertahankan perhatian itu.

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

## Pemakaian

Salin isi repo ke `~/.codex/skills/growtopia-blacky/` atau `~/.claude/skills/growtopia-blacky/` sehingga [SKILL.md](SKILL.md) berada langsung di dalamnya. Ikutkan folder `references`, `assets` dan `scripts`.

1. Baca brief terakhir. Untuk MV sejenis *After the Bell*, pakai satu bidang 16:9 pada 18 fps. Contoh *Refrain* dan *Organ Piano GT* menggunakan 24 fps. Pertahankan waktu aksi dan sinkronisasi audio saat mengganti laju gambar.
2. Tinjau [contoh visual](references/gallery.md), susun pemeran dan lokasi baru, lalu uji satu shot tenang dan satu shot aktif.
3. Periksa [suara](references/audio.md), [render](references/render.md) dan [thumbnail](references/thumbnail.md). Video, rekaman sumber dan koleksi sprite mentah tetap di proyek lokal.
4. Tunjukkan hasil dan tanyakan apakah pengguna ingin langsung push ke Git atau memperbaiki sesuatu dahulu.
