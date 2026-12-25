# Panduan pemasangan — Sarung Atlas v0.3.0

## Jenis paket
Ini adalah **web app/showcase mandiri (PWA)** dengan simulasi efek skill Canvas 2D. Bukan APK Android dan bukan installer skin Mobile Legends. Paket ini tidak mengganti file game, tidak memodifikasi klien MLBB, dan tidak melewati proteksi game.

## Cara termudah memasang di Android
PWA harus dibuka melalui situs HTTPS (atau localhost untuk pengujian). Membuka file HTML langsung dari pengelola berkas tidak mengaktifkan service worker/PWA.

1. Unduh ZIP `Sarung-Atlas-HTML.zip` dan ekstrak.
2. Unggah seluruh isi folder `Sarung-Atlas` ke hosting website HTTPS milik Anda. Jangan memisahkan `index.html`, folder `assets`, `js`, atau file `manifest.webmanifest` dan `service-worker.js`.
3. Buka alamat website tersebut di Google Chrome Android.
4. Tunggu sampai halaman tampil sepenuhnya setidaknya satu kali.
5. Buka menu Chrome (⋮), pilih **Install app** atau **Tambahkan ke layar utama**. Nama menu dapat berbeda sesuai versi Chrome.
6. Konfirmasi pemasangan. Ikon **Sarung Atlas** akan muncul di layar utama.
7. Buka ikon tersebut seperti aplikasi biasa. Setelah kunjungan pertama berhasil, app shell dapat dibuka tanpa koneksi internet.

## Cara memasang di iPhone/iPad
1. Host paket di alamat HTTPS.
2. Buka alamatnya menggunakan Safari.
3. Tekan tombol Share/Bagikan.
4. Pilih **Add to Home Screen / Tambahkan ke Layar Utama**.
5. Pastikan nama Sarung Atlas, lalu tekan Add/Tambahkan.

Dukungan offline dan perilaku instalasi dapat berbeda menurut versi iOS dan kebijakan cache browser.

## Menjalankan di komputer untuk mencoba
Dengan Python 3 terpasang, buka terminal di folder proyek lalu jalankan:
```sh
python3 -m http.server 8080
```
Buka `http://localhost:8080` pada browser. Ini cocok untuk pengujian lokal; perangkat lain tidak otomatis dapat mengakses alamat localhost komputer.

## Membuat ZIP sendiri
```sh
python3 tools/build_package.py
```
Hasilnya: `dist/Sarung-Atlas-HTML.zip`.

## Integrasi ke website lain
Salin seluruh folder hasil ekstrak ke website, lalu gunakan iframe:
```html
<iframe
  src="./Sarung-Atlas/index.html"
  title="Sarung Atlas skill showcase"
  loading="lazy"
  style="width:100%; min-height:760px; border:0; display:block;"
  allow="fullscreen">
</iframe>
```

## Jika tidak muncul pilihan Install
- Pastikan alamat memakai HTTPS (kecuali localhost).
- Pastikan file `manifest.webmanifest`, `service-worker.js`, dan ikon `assets/sarung-atlas-icon.svg` dapat dibuka.
- Pastikan semua folder diunggah dengan struktur aslinya.
- Muat ulang halaman setelah upload selesai.

**Catatan:** Instalasi ini menambahkan web app Sarung Atlas ke layar utama ponsel. Ini tidak memasang skin ke dalam game Mobile Legends.