# astronot-bacapaper 🚀📖

> 📦 Bagian dari kumpulan [**astronot**](https://github.com/Afiq222/astronot): kumpulan skill Claude Code buat pejuang skripsi, TA, dan tesis.

Skill [Claude Code](https://docs.claude.com/en/docs/claude-code) buat **baca satu paper (PDF) dan bikin catatan baca terstruktur: masalah, metode, data, hasil, bukti dengan nomor halaman, batasan, dan kalimat yang layak dikutip.**

## Buat apa?

- Mau nyiapin bahan Bab 2 tanpa salah kutip.
- Dosen nanya "itu halaman berapa?" dan kamu perlu jawaban cepat.
- Banyak paper numpuk dan kamu butuh catatan yang seragam.

## Cara kerjanya

1. **Ekstrak teks per halaman**: `ekstrak_halaman.py` nulis teks dengan penanda `=== HALAMAN PDF n ===`; halaman kosong (pindaian) ditandai.
2. **Baca berurutan**: abstrak → pendahuluan → gambar/tabel → metode → evaluasi → hasil → batasan.
3. **Isi catatan** dari templat: tiap klaim penting punya halaman dan kutipan pendek bahasa asli.
4. **Tandai status bacaan**: penuh / sebagian / dipindai.
5. **Bagian "Buat TA-ku"**: menguatkan apa, dikutip di bab mana, beda dengan penelitianmu apa.
6. **Cek status terbit**: jurnal/prosiding atau *preprint*, DOI, versi terbit.

## Contoh ngobrol

- "Bacain paper.pdf dan bikin catatan bacanya."
- "Halaman berapa yang ngomongin metode evaluasinya?"

## Isi repo

| Berkas | Isi |
|---|---|
| `SKILL.md` | Alur dan aturan |
| `references/templat_catatan.md` | Templat catatan baca satu paper |
| `references/cara_baca_cepat.md` | Urutan baca dan tanda paper yang perlu dicurigai |
| `scripts/ekstrak_halaman.py` | Ekstrak teks PDF per halaman |

## Pasang

```
git clone https://github.com/Afiq222/astronot-bacapaper "$HOME/.claude/skills/astronot-bacapaper"
```

Butuh `pip install pymupdf`. Skrip bisa diuji dengan menjalankannya tanpa argumen (`python scripts/<nama>.py`).

## 🌍 Pakai di luar Claude Code

Format skill ini (`SKILL.md` + `references/` + `scripts/`) adalah format **Agent Skills**.

- **claude.ai / Claude Desktop:** unduh ZIP repo ini, lalu unggah lewat Settings → Capabilities → Skills (nama menu bisa beda tiap versi). ✅ Jalan; unggah PDF di percakapan.
- **ChatGPT / Gemini:** bikin Custom GPT atau Gem, tempel isi `SKILL.md` (tanpa bagian `---` paling atas) ke instruksi, dan unggah `references/` sebagai berkas pengetahuan. Skrip tidak jalan otomatis.
- **Alat coding lain:** cek dokumentasinya soal dukungan format `SKILL.md`, lalu salin folder ini ke tempat yang ditentukan.

## Batasan

- PDF hasil pindaian nggak bisa dibaca otomatis.
- Nomor halaman PDF bisa beda dengan halaman cetak; catatan nyebut selisihnya.
- Ringkasan itu bahan; baca sendiri bagian yang mau kamu kutip.
- Contoh kalimat dari Claude itu bahan; tulis ulang pakai gayamu.

---

## 🚀 Seri astronot

Semua skill ada di satu tempat: [**github.com/Afiq222/astronot**](https://github.com/Afiq222/astronot).

| Skill | Buat apa |
|---|---|
| [astronot-nulis](https://github.com/Afiq222/astronot-nulis) | Nulis dan revisi naskah per versi, ditelaah dua "penelaah" |
| [astronot-telaah](https://github.com/Afiq222/astronot-telaah) | Telaah naskah kayak dosen penguji dan telaah masukan dosen |
| [astronot-cekkutipan](https://github.com/Afiq222/astronot-cekkutipan) | Cek kutipan terhadap PDF sumber, stabilo buktinya |
| [astronot-nyaripaper](https://github.com/Afiq222/astronot-nyaripaper) | Nyari dan nyatet pencarian literatur secara sistematis |
| [astronot-bacapaper](https://github.com/Afiq222/astronot-bacapaper) | Catatan baca satu paper dengan nomor halaman |
| [astronot-bandingin](https://github.com/Afiq222/astronot-bandingin) | Tabel pembanding paper dan paragraf kebaruan yang aman |
| [astronot-padatkan](https://github.com/Afiq222/astronot-padatkan) | Mangkas naskah yang kelebihan halaman tanpa ngubah isi |
| [astronot-humanizer-id](https://github.com/Afiq222/astronot-humanizer-id) | Tulis ulang paragraf yang kerasa AI jadi natural |
| [astronot-protokol](https://github.com/Afiq222/astronot-protokol) | Protokol eksperimen: pembekuan aturan dan penandaan butir |
| [astronot-konteks](https://github.com/Afiq222/astronot-konteks) | Berkas konteks proyek biar sesi baru langsung nyambung |
| [astronot-rilis](https://github.com/Afiq222/astronot-rilis) | Terbitin skill/proyek ke GitHub dengan aman dan gampang ditemukan |
| [astronot-latiansidang](https://github.com/Afiq222/astronot-latiansidang) | Latian sidang bareng Claude sebagai dosen penguji |
| [astronot-beresinfolder](https://github.com/Afiq222/astronot-beresinfolder) | Beresin folder TA tanpa ngehapus apa pun |

## Lisensi

MIT. Bebas dipakai, diubah, dan dibagikan; lihat berkas `LICENSE`.
