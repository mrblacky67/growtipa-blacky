# Standar karakter Growtopia

Gunakan kepala, badan, tangan, mata, mulut dan item GT asli. Rancang pemeran baru untuk setiap cerita. Ambil petunjuk warna, bentuk, ekspresi dan fungsi aksesori dari referensi. Padukan ulang item yang ada. Pertahankan proporsi avatar dan hindari menggambar ulang muka atau menggantinya dengan karakter 3D.

![Delapan kostum After the Bell dalam ukuran dan pencahayaan pembanding](../assets/after-the-bell/cast.png)

Lihat [gerak karakter di Sinner’s Voice](sinners-voice-animation.md) untuk penempatan poni per item, pakaian tampak belakang, artikulasi vokalis, genggaman gitar dan pengujian kontak sepatu.

## Memilih item

Urutan dibaca dari kiri ke kanan, mulai baris atas. Ini contoh kombinasi yang dipakai di *After the Bell*. Warna pada lembar pemeran bisa berbeda dari warna item asli karena pewarnaan ulang.

| No. | Rambut dan detail kepala | Pakaian atau aksen | Yang perlu dicek |
| --- | --- | --- | --- |
| 1 | Long Blonde Bangs, Long Black Hair, Butterfly Hair Pin | Seragam, Formal Rose Necktie, Crystal Cape | Poni mengikuti dahi dan pita tidak menyentuh mata. |
| 2 | Ponytail, Hot Pink Highlights, Star Captain’s Hat, Eyepatch | Command Class Uniform, Aviator Scarf | Topi menempel di rambut. Satu mata yang tampak masih memberi arah pandang. |
| 3 | Platinum Blonde Hair, Long Brown Hair, Rose Hairpin | Aviator Jacket, Winter Scarf | Poni pendek menyisakan kelopak dan sudut alis. |
| 4 | Seafoam Hair, Pink Pageboy, Golden Halo | Seragam, Winter Scarf, Cloud Nine Cape | Jarak halo mengikuti kemiringan kepala. |
| 5 | Messy Braid, Frangipani | Seragam, Green Bowtie, Pastel Tie | Kepang di sisi kepala dan bunga tidak menutupi pipi. |
| 6 | Twintail Hair, Black Beret | White Suit Jacket, Silk Scarf | Pangkal rambut dan baret berputar bersama kepala. |
| 7 | Long Brown Hair, Hot Pink Highlights, Ancient Pin | Velour Space Uniform, Cape of Shadows | Ujung jubah boleh bergerak setelah badan berhenti. |
| 8 | Messy Braid, Pink Hair Bow, Black-Rimmed Glasses | Country Tweed Waistcoat & Tie, Plaid Skirt | Posisi bingkai mengikuti kedua mata. |

Bandingkan 5 dan 8. Keduanya memakai kepang yang sama. Kacamata, pita, dasi, warna dan bentuk luar membuat pemakainya mudah dibedakan.

## Rambut, wajah dan kostum

1. Pasang kepala polos di koordinat asli sprite. Simpan titik asal sel 32 × 32 dan ruang transparannya. Bila harus memotong tepi transparan, tambahkan kembali offset potongan saat memasang bagian itu.
2. Susun rambut belakang, kepala, mata dan mulut, kemudian poni serta item depan. Satukan poros putarnya. Sejajarkan pangkal di pelipis dan garis poni di dahi. Periksa rambut panjang secara terpisah karena asal sel bisa berbeda. Jangan memberi satu offset vertikal ke semua gaya.
3. Cek kepala netral, menoleh, miring, berkedip dan saat tangan terangkat. Pangkal rambut harus tetap menempel dan bentuk tengkorak tertutup. Mata yang sengaja tertutup aksesori boleh terhalang. Mata yang mengarahkan perhatian harus terbaca.
4. Pilih mata dan mulut secara terpisah. Awali gerak dengan tatapan sebelum kepala menyusul. Hindari taring dan sel mata merah `player_eyes (0,3)`. Untuk marah, coba mata setengah tertutup `(3,3)` dengan mulut masam `(0,2)`.
5. Letakkan sepatu di belakang celana atau rok. Saat karakter menghadap kiri, letakkan lengan dan tangan kiri layar di belakang badan dan yang kanan di depan. Saat menghadap kanan, letakkan lengan dan tangan kanan layar di belakang badan dan yang kiri di depan. Cek tumpukan di bahu sebelum dan sesudah membalik sprite. Ikat prop ke ujung tangan. Saat dilepas, mulailah lintasan dari posisi terakhir genggaman.

Uji dua arah hadap dengan `python -B scripts/check_arms.py` dari folder skill setelah memasang Pillow dan NumPy. Tes ini mengayunkan kedua tangan ke dalam dan memeriksa sisi baju yang tertutup tangan.

| Poni dan mata | Tangan dan arah pandang |
| --- | --- |
| ![Potret berambut merah muda](../assets/after-the-bell/f028.jpg) | ![Pesawat bertumpu di tangan](../assets/after-the-bell/f180.jpg) |

## Shading dan pijakan

Beri bayang dari poni pada dahi, pantulan lingkungan pada rahang dan rim di sisi yang menghadap sumber. Pisahkan masker kulit dari rambut. Tahan highlight agar poni putih masih punya tekstur. Cek arah cahaya pada tangan dan prop yang berdekatan. Saat membuat siluet, pisahkan kepala dari struktur di belakangnya.

| Kelas malam | Aula jam |
| --- | --- |
| ![Pesawat menghubungkan dua tokoh](../assets/after-the-bell/f227.jpg) | ![Dua baris pemeran di lantai berpola](../assets/refrain/hall.jpg) |

Tandai titik telapak, bayang kontak pendek dan arah bayang panjang. Uji gerak menyamping dengan kedua kaki diam. Jika lantai meluncur di bawah sepatu, samakan bidang tumpuan. Periksa celah antarkepala di setiap baris serta aksesori yang mendekati wajah tokoh lain. Tinjau lembar pemeran dalam cahaya netral dan satu frame di dalam set sebelum render panjang.

## Tangan POV

![Tangan dan tuts Organ Piano GT](../assets/piano/hands.jpg)

Pada *Organ Piano GT*, satu sprite lengan pemain 6 × 10 dipakai per sisi dengan sambungan pergelangan utuh. Gunakan arah kiri dan kanan dari sudut pandang pemain. Bayang tangan makin dekat ke permukaan ketika tangan turun. Tuts yang ditekan mengikuti titik kontak. Satu tangan GT bisa menutup beberapa tuts, jadi prioritaskan keterbacaan gestur.

[Background dan kedalaman](backgrounds.md) · [Kamera aksi dan POV](action-camera.md) · [Galeri](gallery.md)
