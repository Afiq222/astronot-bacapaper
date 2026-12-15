"""Ekstrak teks PDF per halaman dengan penanda '=== HALAMAN PDF n ===' (halaman PDF mulai 1).

Pakai (butuh pymupdf: pip install pymupdf):
  python ekstrak_halaman.py paper.pdf paper.txt [--halaman 3-6]
Halaman yang teksnya (hampir) kosong ditandai [TEKS KOSONG: mungkin hasil pindaian].
Nomor halaman PDF bisa beda dengan nomor halaman cetak; catat selisihnya di catatan baca.
"""
import argparse, sys


def rentang(spec, total):
    """'3-6' -> [3,4,5,6]; '2,5-6' -> [2,5,6]; None -> semua. Dipotong ke 1..total."""
    if not spec:
        return list(range(1, total + 1))
    out = []
    for bagian in spec.split(','):
        if '-' in bagian:
            a, b = bagian.split('-')
            out += range(int(a), int(b) + 1)
        else:
            out.append(int(bagian))
    return [h for h in out if 1 <= h <= total]


def format_halaman(nomor, teks):
    isi = teks.strip()
    if len(isi) < 20:
        isi = '[TEKS KOSONG: mungkin hasil pindaian]'
    return f'=== HALAMAN PDF {nomor} ===\n{isi}\n'


def main():
    import fitz
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('keluaran')
    ap.add_argument('--halaman')
    a = ap.parse_args()
    d = fitz.open(a.pdf)
    hal = rentang(a.halaman, len(d))
    with open(a.keluaran, 'w', encoding='utf-8') as f:
        for n in hal:
            f.write(format_halaman(n, d[n - 1].get_text()) + '\n')
    print(f'{len(hal)} halaman dari {len(d)} -> {a.keluaran}')


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        assert rentang('3-5', 10) == [3, 4, 5]
        assert rentang('2,5-6', 10) == [2, 5, 6]
        assert rentang('8-12', 10) == [8, 9, 10]
        assert rentang(None, 3) == [1, 2, 3]
        assert format_halaman(2, 'x').startswith('=== HALAMAN PDF 2 ===\n[TEKS KOSONG')
        assert 'isi halaman yang cukup panjang' in format_halaman(1, 'isi halaman yang cukup panjang')
        print('uji diri ok')
    else:
        main()
