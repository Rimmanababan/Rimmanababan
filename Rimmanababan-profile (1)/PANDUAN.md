# Panduan Pemasangan

Isi paket ini adalah seluruh file untuk repo profil `Rimmanababan/Rimmanababan`.

## Isi folder `Rimmanababan/`

```
Rimmanababan/
├── README.md                      Halaman profil GitHub
├── assets/
│   ├── banner.png                 Banner di bagian atas profil
│   ├── footer.png                 Footer di bagian bawah profil
│   ├── game-preview.png           Gambar pratinjau game
│   └── source/                    File sumber banner/footer dan skrip render
├── docs/
│   └── index.html                 Game "Tangkap Hadiah" (kode lengkap)
└── .github/workflows/
    ├── snake.yml                  Animasi ular di grafik kontribusi
    └── profile-cards.yml          Kartu statistik GitHub
```

## 1. Prasyarat

Repo `Rimmanababan` harus berstatus **Public**. Pada repo privat, gambar di README tidak
tampil dan GitHub Pages tidak berjalan di akun gratis.
Ubah lewat **Settings → General → Danger Zone → Change visibility**.

## 2. Mengunggah file

Ekstrak zip, lalu di repo klik **Add file → Upload files** dan seret ketiga item berikut:
`README.md`, folder `assets`, dan folder `docs`. Klik **Commit changes**.

Pastikan di daftar unggahan namanya terbaca `assets/...` dan `docs/...`, tanpa awalan
`Rimmanababan/`. Kalau ada awalan itu, berarti folder induknya ikut terunggah.

## 3. Memasang animasi ular dan kartu statistik

Folder `.github` tidak ikut terunggah lewat seret-dan-lepas di semua perangkat, jadi buat
dua file ini secara manual:

1. Klik **Add file → Create new file**.
2. Ketik nama `.github/workflows/snake.yml`, tempel isi file `snake.yml` dari paket, lalu commit.
3. Ulangi dengan nama `.github/workflows/profile-cards.yml` dan isi `profile-cards.yml`.
4. Buka **Settings → Actions → General → Workflow permissions**, pilih
   **Read and write permissions**, lalu **Save**.
5. Buka tab **Actions**. Workflow ular berjalan otomatis setelah commit.
   Untuk kartu statistik, pilih **GitHub-Profile-Summary-Cards → Run workflow**.

Animasi ular tersimpan di branch `output`. Kalau folder `.github` dihapus atau repo dibuat
ulang, animasi ini ikut hilang sampai kedua file di atas dipasang lagi.

## 4. Mengaktifkan game (GitHub Pages)

1. Buka **Settings → Pages**.
2. Pada **Build and deployment**, pilih **Deploy from a branch**.
3. Pilih branch **main** dan folder **/docs**, lalu **Save**.
4. Tunggu 1-3 menit. Game tersedia di `https://rimmanababan.github.io/Rimmanababan/`.

## 5. Mengubah banner atau footer

Edit `assets/source/banner.html` atau `footer.html` (teks, warna, dan foto), lalu jalankan:

```
pip install playwright
playwright install chromium
python assets/source/render.py
```

Skrip membuat ulang `banner.png` dan `footer.png` di folder `assets`.

## 6. Yang masih perlu diisi

Di `README.md`, ganti `EMAIL@gmail.com` dan dua `USERNAME` (LinkedIn dan Instagram) di
bagian Kontak.
