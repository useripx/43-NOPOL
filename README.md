<div align="center">

# 🚗 Random NOPOL (Nomor Polisi) Generator

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-000000?style=for-the-badge&logo=windows&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/43-NOPOL?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![PyInstaller](https://img.shields.io/badge/Build-PyInstaller-orange?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Skrip baris perintah (CLI) untuk menghasilkan data plat nomor kendaraan acak (*Nomor Polisi / NOPOL*) di Indonesia dengan efek pengetikan terminal yang unik.**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 43 (NOPOL)** adalah skrip utilitas berbasis Terminal yang mengotomatisasi pembuatan data simulasi untuk plat nomor kendaraan di Indonesia. Proyek ini sangat bermanfaat bagi Anda yang membutuhkan *dataset* Nomor Polisi buatan secara cepat untuk keperluan *testing* aplikasi (seperti aplikasi sistem parkir, *computer vision* pendeteksi plat, atau manajemen kendaraan).

Program ini terdiri dari dua versi. Pertama adalah **Nopol.py** (dengan kode wilayah yang sudah ditentukan secara statis), dan kedua adalah **platas.py** yang mengizinkan *user* untuk menginput huruf kode wilayah secara bebas beserta jumlah plat yang ingin dicetak.

## ✨ Fitur Utama

- 🔡 **Kustomisasi Kode Wilayah** — Pengguna bebas memasukkan kode wilayah manapun (misal `B` untuk Jakarta, `BA` untuk Padang, `D` untuk Bandung), dan sistem membatasinya otomatis maksimal 3 karakter awal.
- 🔢 **Sistem Acak Format NOPOL** — Menghasilkan kombinasi angka acak dari rentang `1` hingga `9999` dan kombinasi huruf belakang (suffix) sebanyak 1-3 abjad acak dari *ASCII Uppercase*.
- ⌨️ **Efek Mesin Tik (Typewriter)** — Memanfaatkan manipulasi `sys.stdout.write` dan `time.sleep` untuk memberikan animasi mengetik per karakter, memberikan *feel* proses ekstraksi data pada layar konsol Anda.
- 📦 **Tersedia Dalam Format .exe** — Melalui `platas.spec`, skrip telah dikompilasi sehingga bisa dijalankan seketika di OS Windows tanpa harus punya instalasi Python.

## 📁 Struktur Proyek

```
43 NOPOL/
├── Nopol.py        # Skrip generator statis (contoh area 'AG', 1000 iterasi)
├── platas.py       # Skrip dinamis (user input kode daerah & jumlah cetak)
├── platas.spec     # File konfigurasi PyInstaller
├── yaa.ico         # Icon eksekusi
├── build/          # Folder log temporary build PyInstaller
└── dist/           # Folder aplikasi mandiri executable (.exe)
```

## 🚀 Cara Menjalankan

### Prasyarat

- **Python 3.x** telah terpasang.
- Menggunakan modul standar (*Standard Library*) yaitu `sys`, `time`, `random`, dan `string`. Oleh karena itu tidak butuh tambahan instalasi dari `pip`.

### Menjalankan Program (Dinamis)

Direkomendasikan menggunakan file `platas.py` agar Anda dapat mengatur *input*. Arahkan terminal Anda ke *path* ini lalu jalankan:

```bash
python platas.py
```

### Panduan Interaksi

1. Akan muncul tulisan `Masukkan Kode Daerah: `.
2. Ketik huruf depan dari wilayah plat Anda (contoh: `BA`) dan tekan Enter.
3. Selanjutnya `Masukkan Jumlah yang ingin di cetak: `. Ketikkan angka (contoh: `10`), lalu tekan Enter.
4. Terminal akan mencetak hasil acaknya satu per satu dengan efek animasi terminal lambat.
   **Contoh Output:**
   ```text
   BA 3942 JKL
   BA 91 V
   BA 1002 AQ
   BA 42 XF
   ...
   ```
5. Tekan sembarang tombol `Enter` jika program sudah selesai agar *console* dapat menutup sendiri.

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| String Generation | Modul `string.ascii_uppercase`, `random.choice` |
| Animasi CLI | `sys.stdout`, `time.sleep` |
| Batasan Input | List/String slicing `[:3]` |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
