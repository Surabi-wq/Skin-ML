# Panduan pemasangan paket HTML — Sarung Atlas

## Apa yang dipasang?
Paket ini adalah **showcase HTML mandiri** dengan simulasi efek skill Canvas 2D. Paket ini dapat dipasang pada website/proyek HTML milik sendiri. Paket ini **bukan installer skin untuk klien Mobile Legends**, tidak mengganti file game, dan tidak melewati proteksi game.

## Cara menjalankan langsung di Android
1. Unduh dan ekstrak `Sarung-Atlas-HTML.zip`.
2. Buka folder `Sarung-Atlas`.
3. Buka `index.html` menggunakan browser modern. Jika browser membatasi JavaScript module dari `file://`, jalankan melalui server statis lokal atau hosting HTTPS.

## Integrasi ke halaman HTML yang sudah ada
1. Salin seluruh folder `Sarung-Atlas` ke direktori website Anda.
2. Tambahkan iframe berikut pada halaman yang ingin menampilkan showcase:

```html
<iframe
  src="./Sarung-Atlas/index.html"
  title="Sarung Atlas skill showcase"
  loading="lazy"
  style="width:100%; min-height:760px; border:0; display:block;"
  allow="fullscreen">
</iframe>
```

3. Sesuaikan path `src` dengan lokasi folder pada website Anda.

## Integrasi tanpa iframe
Jangan hanya menyalin satu file JavaScript. Showcase membutuhkan file `styles.css`, modul `js/main.js`, `js/effects.js`, dan aset `assets/atlas-mark.svg` dengan struktur direktori yang tetap. Cara paling aman adalah meng-host seluruh folder lalu menautkan halaman `index.html`.

## Cara membuat ZIP sendiri
Pastikan Python 3 tersedia, lalu jalankan:

```sh
python3 tools/build_package.py
```

Hasilnya berada di `dist/Sarung-Atlas-HTML.zip`.

## Tentang video referensi
Langkah pemasangan pada video YouTube yang sebelumnya dibagikan belum dapat diverifikasi karena transkrip/isi videonya tidak tersedia melalui akses yang ada. Karena itu, panduan ini hanya menjamin alur pemasangan HTML/web yang dijelaskan di atas. Untuk menyesuaikan dengan metode tertentu pada video, diperlukan tangkapan layar atau urutan langkah pemasangan dari video tersebut.
