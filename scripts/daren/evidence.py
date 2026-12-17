import base64
import json
from pathlib import Path

import cv2 as cv
import numpy as np
from anchors import grab
from diagnose import length, rig, trace
from readout import data, source
from skyline import labels
from summarize import window

titles = [
    "My Broken Mariko",
    "Sakamoto Days",
    "After God",
    "Blue Archive",
    "Blue Lock",
    "Jujutsu Kaisen",
    "Gokurakugai",
    "After the Bell GT",
]
parts = [
    (
        3,
        [2357, 2371, 2381, 2393, 2405, 2417],
        "Potret yang tenang",
        "Tatap mata di kanan atas. Wajah bergeser perlahan, ujung rambut bergerak bebas ke kiri dan flare melintasi ruang kosong. Tulisan di kiri menjadi acuan yang nyaris diam.",
        "Biarkan pose terbaca. Tempatkan koreksi kepala dan drift kamera pada waktu berbeda. Gunakan rambut untuk menyelesaikan gerak.",
    ),
    (
        3,
        [1972, 1975, 1979, 1986, 1995, 2003],
        "Fokus berpindah di dalam album",
        "Amati tepi foto ketika detailnya melembut, kembali jelas dan berubah lagi. Ukuran bingkai hampir tetap.",
        "Tahan sudut kamera pada album. Coba satu perpindahan fokus saat penonton beralih ke tokoh.",
    ),
    (
        3,
        [2175, 2185, 2193, 2201, 2211, 2223, 2232],
        "Cahaya memisahkan grup",
        "Periksa persentase terang di setiap sampel. Sesudah setiap bidang putih, siluet dan warna kelompok baru muncul.",
        "Pisahkan puncak cahaya dari pose penting. Sisakan bentuk jelas setelah transisi. Gunakan area terang lokal bila kilat terasa mengganggu.",
    ),
    (
        3,
        [2292, 2302, 2313, 2322, 2335, 2350],
        "Bukit, meteor, lalu hening",
        "Di antara dua ujung shot, meteor bergeser sekitar 98 px ke kiri dan 124 px ke bawah. Badan hanya sekitar 33 px ke kiri dan 1 px ke atas. Flare melintasi sisi kanan.",
        "Pertahankan kaki pada lereng. Lewatkan cahaya di dekat siluet tanpa membuat seluruh lereng mengikuti meteor.",
    ),
    (
        1,
        [6204, 6210, 6216, 6222, 6228, 6237],
        "Tiga gedung membuka ruang",
        "Ikuti titik jingga pada gedung dekat dan dua titik hijau pada gedung jauh. Setelah dua titik jauh diselaraskan, titik dekat masih bergeser 135 px ke kiri dan 45 px ke bawah.",
        "Uji dengan dua gedung jauh dan satu pagar dekat. Jika satu zoom bisa menyelaraskan ketiganya, cek lagi kedalaman dan lintasan kamera.",
    ),
    (
        1,
        [3846, 3849, 3855, 3860, 3864],
        "Profil di antara kabel",
        "Posisi ujung hidung hampir tetap, sedangkan tiang bergeser ke kiri. Kilau bergerak melintasi rambut dan rahang.",
        "Sisakan celah di depan hidung. Biarkan objek dekat menyingkap latar, hindari garis kabel tersangkut di mata.",
    ),
    (
        1,
        [5166, 5190, 5204, 5213, 5219, 5230, 5249],
        "Waktu untuk membaca benturan",
        "Di antara dua sapuan, diagonal lengan dan rantai tampil tajam di bidang terang. Setelah kabur, lengan terbaca lagi.",
        "Percepat ke kontak, jaga satu diagonal, lalu beri pose waktu. Periksa siluet sebelum menambah shake.",
    ),
    (
        2,
        [435, 442, 451, 459, 465, 473],
        "Koreksi kecil pada bidikan",
        "Pantau ikon baterai di kanan atas. Ikon tetap di tempat saat bangunan dan subjek bergeser. Fokus sempat lepas lalu kembali.",
        "Pisahkan overlay layar dari bidang dunia. Beri sedikit jeda sebelum mengoreksi posisi subjek. Biarkan framing kembali tenang.",
    ),
    (
        2,
        [1614, 1626, 1638, 1652, 1666],
        "Celah di balik bahu",
        "Bahu gelap di kanan menahan perhatian di sisi seberangnya. Figur kecil di kiri terbaca lewat celah ke arah cahaya.",
        "Rancang besar bahu dan lebar celah sebelum bergerak. Matikan flare ketika mengecek siluet.",
    ),
    (
        0,
        [459, 465, 472, 480, 488, 495, 502],
        "Tangan melewati lensa",
        "Telapak melewati lensa, lalu bentuk jari terbaca sejenak sebelum gambar memutih.",
        "Uji pose telapak dan arah pergelangan. Terapkan smear pada tangan, jaga arah ruang saat penonton mencari target.",
    ),
    (
        0,
        [597, 603, 610, 617, 624, 631],
        "Mata dan gelembung",
        "Mata bergerak sekitar 28 px ke kanan. Tepi gelembung besar bergeser sekitar 285 px. Gerak air punya kecepatannya sendiri.",
        "Pisahkan gerak objek dari hitungan parallax. Sisakan bagian wajah yang tenang di antara benda lewat.",
    ),
    (
        4,
        [745, 759, 773, 787, 801, 813],
        "Kecepatan di belakang bahu",
        "Tubuh relatif mudah diikuti. Garis dan perubahan cahaya di belakang bahu membawa kesan laju.",
        "Ikuti dada, proyeksikan garis lapangan ke tanah dan pastikan pijakan cocok saat dilihat tanpa blur.",
    ),
    (
        4,
        [1092, 1097, 1099, 1103, 1109, 1114],
        "Tujuan lari sudah terang",
        "Tubuh besar mengisi kiri, pelari kecil di kanan menuju cahaya sian. Perhatikan arah gerak bola dibandingkan pelari.",
        "Sisakan ruang untuk tujuan lari. Buat tiga kurva terpisah untuk bola, pemain dan kamera.",
    ),
    (
        5,
        [522, 523, 525, 528, 529, 530, 532, 533],
        "Sekitar seperempat detik",
        "Dari merah ke siluet kontras, lalu sapuan merah dan panel terbaca lagi. F523–529 berlangsung 0,23 detik. Pilih frame satu per satu karena kontras berubah cepat.",
        "Pada 18 fps, coba empat frame untuk aksen, satu dorongan lokal dan siluet jelas saat pulih. Hindari kedipan terang berulang.",
    ),
    (
        6,
        [2187, 2199, 2211, 2223, 2227],
        "Cahaya menjalar ke dinding",
        "Empat sampel awal memperlihatkan luma bukaan 127 → 177 → 204 → 219 dan dinding 11 → 25 → 42 → 56. Sisi kiri tetap hitam. Setelahnya ada cut ke wajah.",
        "Buat masker cahaya pada kusen dan sisi dinding yang menghadap bukaan. Turunkan pantulan di sisi sebaliknya. Cek arah sumber tanpa bloom.",
    ),
]


def pack(im, w=768):
    return "data:image/jpeg;base64," + base64.b64encode(
        cv.imencode(
            ".jpg",
            cv.resize(im, (w, w * 9 // 16), interpolation=cv.INTER_AREA),
            [1, 89],
        )[1]
    ).decode("ascii")


def collect():
    sources = []
    for i in range(8):
        s = source(i)
        d = data(i)
        assert len(d) == s["count"]
        stat = window(i)
        sources.append(
            dict(
                label=titles[i],
                fps=s["fps"],
                duration=s["seconds"],
                id=s["id"],
                n=len(d),
                med=stat[3],
                p90=stat[4],
                roll=stat[5],
                valid=stat[2],
                level=d.y.round(1).tolist(),
                bright=d.bright.round(1).tolist(),
                step=s["step"],
            )
        )
    cmp = []
    for i, start, step in [(3, 2360, 5), (7, 516, 3)]:
        p = trace(i, True)
        pics = [
            pack(im, 560)
            for k, im in enumerate(grab(i, start, start + 12 * step))
            if k % step == 0
        ]
        cmp.append(
            dict(
                label=titles[i],
                points=p.round(3).tolist(),
                images=pics,
                stat=length(p),
                t0=start / source(i)["fps"],
            )
        )
    r = range(516, 553, 3)
    off = rig(r, 1.0) - rig(r, 0.0)
    off -= off[0]
    sky = np.loadtxt("skyline.csv", delimiter=",", skiprows=1)
    chapters = []
    for i, frames, name, detail, tip in parts:
        pics = []
        for j, im in enumerate(grab(i, frames[0], frames[-1])):
            f = frames[0] + j
            if f not in frames:
                continue
            points = []
            if i == 1 and frames[0] == 6204:
                for idx, (_, x, y, w, h) in enumerate(labels):
                    dx, dy, z, c = sky[j, 1 + 4 * idx : 5 + 4 * idx]
                    assert c > 0.90
                    points.append(
                        [
                            round((x + dx + round(z * w) / 2) / 9.6, 2),
                            round((y + dy + round(z * h) / 2) / 5.4, 2),
                        ]
                    )
            pics.append(dict(f=f, im=pack(im), dots=points))
        assert len(pics) == len(frames)
        chapters.append(dict(i=i, name=name, detail=detail, tip=tip, samples=pics))
    return dict(src=sources, compare=cmp, off=off.round(3).tolist(), chapters=chapters)


if __name__ == "__main__":
    payload = collect()
    Path("evidence.json").write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf8"
    )
    print(
        "Frames",
        sum(len(a["samples"]) for a in payload["chapters"]),
        "comparisons",
        len(payload["compare"][0]["images"]),
    )
