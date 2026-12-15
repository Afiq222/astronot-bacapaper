---
name: astronot-bacapaper
description: Baca satu paper (PDF) dan bikin catatan baca terstruktur: masalah, metode, data, hasil, bukti dengan nomor halaman, batasan, dan kalimat yang layak dikutip. Pakai kalau pengguna bilang "bantu baca paper ini", "ringkas jurnal ini", "catatan baca", "paper ini ngomong apa", "halaman berapa yang ngomongin X", atau mau nyiapin bahan Bab 2 tanpa salah kutip. Semua catatan disertai halaman dan ditandai mana yang sudah dibaca.
---

# astronot-bacapaper 🚀📖

Ngeringkas paper itu gampang; ngeringkas **tanpa salah kutip** itu susah. Skill ini bikin catatan baca yang tiap klaimnya punya nomor halaman dan kutipan pendek dari paper-nya, jadi pas nulis Bab 2 atau pas dosen nanya "ini halaman berapa?", kamu tinggal buka catatan.

## Alurnya

1. **Ambil teks per halaman.** `python scripts/ekstrak_halaman.py paper.pdf paper.txt` ngeluarin teks dengan penanda `=== HALAMAN PDF n ===`. Bisa juga `--halaman 3-6`. Kalau teksnya kosong atau berantakan (PDF hasil pindaian, dua kolom rusak), bilang ke pengguna, jangan nebak.
2. **Baca berurutan** pakai `references/cara_baca_cepat.md`: judul dan abstrak, pendahuluan (gap dan kontribusi), metode, evaluasi, hasil, batasan, kesimpulan. Catat halaman tiap temuan.
3. **Isi catatan** pakai templat `references/templat_catatan.md`. Aturan isi: setiap klaim penting punya `(hlm. N)` dan, untuk angka atau klaim sensitif, kutipan pendek dalam bahasa aslinya.
4. **Tandai status bacaan**: bagian mana yang dibaca penuh, mana yang cuma dipindai, mana yang belum. Jangan pura-pura baca semuanya.
5. **Isi bagian "Buat TA-ku"**: paper ini menguatkan apa, dikutip di bab mana, dan apa bedanya dengan penelitianmu (kalau pembanding). Kalau belum tahu, tulis "belum ditentukan".
6. **Cek status terbit.** Dari halaman pertama: jurnal/prosiding apa, tahun, DOI. Kalau *preprint* (arXiv dll.), tulis jelas dan cek apakah sudah ada versi terbitnya. Salinan arXiv bisa punya nomor halaman beda dengan versi terbit.
7. **Simpan** catatan sebagai `CATATAN_<kunci>.md` di folder catatan kajianmu. Satu paper satu berkas.

## Aturan main

- **Nggak ngarang.** Angka, nama metode, dan hasil harus ada di teks paper. Kalau nggak ketemu, tulis "tidak ditemukan di halaman yang dibaca".
- **Pisahkan yang ditulis penulis paper dan opini kita.** Opini ditaruh di bagian "Catatanku", bukan di ringkasan.
- **Halaman cetak vs halaman PDF.** Sebutkan mana yang dipakai. Sitasi biasanya pakai halaman cetak.
- **Jangan salin panjang-panjang.** Kutipan langsung maksimal satu-dua kalimat; selebihnya parafrase dengan halaman.
- Jangan ngunduh paper dari situs yang memblokir akses otomatis; minta pengguna mengunduh sendiri.
- Ringkasan dari Claude itu bahan. Baca bagian pentingnya sendiri sebelum dikutip di naskah.

## Isi skill

- `references/templat_catatan.md`: templat catatan baca satu paper.
- `references/cara_baca_cepat.md`: urutan baca dan pertanyaan per bagian, untuk paper metode, survei, dan eksperimen.
- `scripts/ekstrak_halaman.py`: ekstrak teks PDF per halaman dengan penanda (butuh pymupdf).
