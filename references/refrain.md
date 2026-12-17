# Midnight Heist • Produksi MV 30 detik

Gunakan contoh ini untuk mempelajari gerak kamera, cahaya karakter, sinkronisasi efek, dan pemeriksaan hasil. Untuk lagu lain, susun ulang pemeran, lokasi, palet, pose dan waktu potong menurut aksinya. Lihat [kode proyek](../scripts/refrain/).

Untuk duel, POV dan benturan, ikuti [panduan kamera aksi](action-camera.md). Kamera Jackpot GT · Rush menjadi contoh buruk yang perlu dihindari.

## Mencoba di Windows

Salin folder `scripts/refrain` ke folder proyek terpisah. Buka PowerShell di salinan itu. Gunakan Python 3.12, OpenGL 3.3, dan GPU dengan encoder NVENC untuk MP4. Contoh diuji pada RTX 5060 Laptop. Pustaka aset disediakan oleh pembuat video. Folder PNG perlu berisi `items_index.json` dan `01_all_rttex_png/game`. Jika font Bodoni tidak tersedia, atur `GT_FONT` ke berkas TTF lokal.

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
$env:GT_PNG = 'D:/edit/asset/Growtopia_Extracted_PNG'
.\.venv\Scripts\python.exe build.py
```

Periksa `Cast.png` dan lima gambar `look*.jpg`. Tes ini dapat berjalan tanpa musik. Perlihatkan pemeran dan satu gambar adegan sebelum membuat rangkaian shot baru. Untuk merender contoh lengkap, sediakan klip audio berdurasi minimal 30 detik yang boleh dipakai. Potong musik agar reff dimulai pada detik nol. Sesuaikan empat pencarian efek di `mix.py` jika nama berkas berbeda. Contoh memakai shutter kamera, detik jam dan dua tekstur suara dari koleksi efek lokal dengan akhiran 8946.mp3 serta 10763.mp3.

```powershell
$env:GT_SFX = 'D:/edit/asset/sfx/sfx'
.\.venv\Scripts\python.exe build.py --song .\chorus.wav --movie
.\.venv\Scripts\python.exe verify.py check
```

Perintah build menimpa keluaran bernama sama di folder kerja. Simpan versi lama sebelum menjalankan ulang. Musik, rekaman referensi, sprite mentah dan hasil render tetap lokal.

## Membaca kode

1. **Potong menurut aksi.** Petakan satu layar 1920 × 1080 pada 24 fps. Tandai awal dan akhir setiap shot di `marks` dalam `refrain.py`. Pakai interval setengah terbuka. Detik 30 berada tepat sesudah frame 719. Tiga sampel shutter dipagari di dalam setiap shot agar dua adegan tidak tercampur.
2. **Pasang kostum.** `source.py` membaca lembar asli. `cast.py` memisahkan mantel, tubuh, kepala dan lengan, membuat tujuh ekspresi serta menyimpan masker wajah. Sejajarkan poni dengan pelipis pada ukuran asli. Pastikan kepala tidak terangkat saat berganti ekspresi. Tumpuk sepatu di belakang celana.
3. **Jaga pijakan.** `theatre.py` menaruh aktor di dua baris. Gunakan proyeksi lantai yang sama untuk titik telapak, bayangan kontak dan karakter. Gerakkan bahu dan kepala relatif terhadap titik itu. `blocking.py` memeriksa 3.390 sampel aktor di empat shot lebar. Sesuaikan daftar shot dan ukuran izin kepala saat mengubah komposisi. Periksa siluet termasuk baris yang berbeda secara visual.
4. **Ikuti tangan.** Hitung posisi prop dari ujung lengan di `motion.py`. Pada saat dilepas, pindahkan kunci dari posisi itu ke lintasan parabola. Beri jeda kecil di tengah gerak sapuan kamera agar wajah dapat terbaca. Kurangi blur pada sapuan cepat. Gerak jubah menyusul bahu.
5. **Pisahkan sumber cahaya.** `stage.py` menghitung arah permukaan dari jarak menuju tepi alfa. `sprite.glsl` membedakan kulit dan rambut, memberi bayang poni, pantulan rahang dan cahaya tepi searah sumber. Tahan kontras baris belakang. Buat bayang pendek di kedua sepatu dan bayang panjang menjauhi lampu.
6. **Atur kedalaman.** `decor.py` serta `printshop.py` membuat aula, jam dan kartu. `clues.py` mengatur sisipan meja dan kartu. Partikel memakai kedalaman, ukuran dan kecepatan berbeda. Redupkan kartu depan saat melewati wajah. Pasang kilau di titik lepas objek. Terapkan halation dan grain bergerak pada resolusi keluaran di `post.glsl`.
7. **Bangun suara.** `mix.py` mencampur ambience, bunyi kartu, impuls rendah dan kilau logam di 48 kHz stereo. Pada 24 fps satu frame berisi 2.000 sampel per kanal. `syllables.npy` memperkirakan bukaan mulut dari energi vokal. Koreksi pose mulut manual untuk dialog dekat. Simpan efek sebagai jalur terpisah.
8. **Periksa file.** `verify.py` mendekode master dan salinan 720p, memeriksa durasi, dimensi, fps, sampel audio dan melaporkan frame gelap atau berulang. Dua frame terakhir pada contoh sengaja hitam. Putar kembali bagian lemparan, transisi dan penutup. Periksa wajah, kaki dan kontak prop pada kecepatan penuh serta per frame.

## Titik tinjau contoh

| Frame | Periksa |
|---|---|
| 12 | Jarak antartokoh dan telapak di aula |
| 86 | Hubungan tangan dan kunci saat lepas |
| 184 | Jarak tokoh kiri depan saat kamera miring |
| 345 | Ketajaman potret dan garis cahaya di rambut |
| 688 | Arah pandangan sebelum lemparan penutup |
