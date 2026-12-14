# 🤖 Telegram Auto Referral Bot - Hajar Engine

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-1.28%2B-green)](https://docs.telethon.dev/)
[![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux%20%7C%20Windows-green)](https://github.com/henarimualimin/autoreferraltelegrambot)
[![GitHub Repo](https://img.shields.io/badge/GitHub-autoreferraltelegrambot-black?logo=github)](https://github.com/henarimualimin/autoreferraltelegrambot)

![Result](./result.jpg)

Script otomasi Telegram berbasis Python yang dirancang untuk mengeksekusi *task airdrop* secara dinamis. Menggunakan **"Hajar Engine"** yang secara cerdas mendeteksi pesan bot, menyelesaikan berbagai jenis captcha, melakukan *auto-join* grup, dan mengirimkan data (Wallet, Sosmed, Email) secara otomatis.

> **⚠️ PENTING (SECURITY WARNING):** 
> Gunakan hanya akun milik sendiri dan patuhi Ketentuan Layanan Telegram serta aturan layanan bot tujuan. Otomasi multi-akun, referral buatan, join/leave massal, atau pemecahan CAPTCHA dapat melanggar aturan layanan dan menyebabkan akun dibatasi atau diblokir. README ini menjelaskan instalasi dan pengelolaan sesi secara aman; **bukan** panduan untuk memanipulasi sistem referral secara ilegal.

---

## ✨ Fitur Utama

- **🔐 Session Manager**: Membuat sesi Telegram baru (Create Session) dengan dukungan OTP dan Password 2FA. Sesi disimpan dengan aman di folder `session/`.
- **🧠 Hajar Engine (Dynamic Task)**: Membaca pesan bot secara *real-time* dan bereaksi sesuai konteks (tidak kaku pada satu bot saja, mendukung banyak bot airdrop).
- **🤖 Auto Captcha (Multiple Types)**:
  - Matematika (Teks & Tombol Inline)
  - Emoji (Pilih gambar yang sama / "What is this?")
  - Gambar (Image-to-Text via API: AntiCaptcha, 2Captcha, AzCaptcha)
- **🔗 Auto Join & Verify**: Otomatis mendeteksi link channel/grup (Public/Private) dan melakukan *join*, termasuk verifikasi tombol (Verify/Check).
- **💸 Auto Submit Data (Strict Mode)**:
  - **Wallet**: Membaca dari file `.txt` (BSC, SOL, TRX, TON, dll). **(Wajib `bsc.txt` untuk BEP-20/EVM, tidak akan kirim random)**.
  - **Sosmed**: Twitter/X, Reddit, Discord, Instagram, Facebook, Medium, TikTok, YouTube, LinkedIn, Snapshot.
  - **Lainnya**: Email, Telegram Username, Kontak Nomor HP.
- **🖱️ Auto Click**: Simulasi klik pada tombol (Submit, Verify, Claim, Next) dan simulasi kunjungan link (YouTube/Twitter) untuk memenuhi syarat task.
- **📝 Full Logging**: Menampilkan log detail pada terminal (apa yang diklik, data apa yang dikirim, captcha apa yang dipecahkan).

---

## 🔑 Cara Mendapatkan & Mengisi `apikey.txt` (Captcha API)

Jika bot airdrop yang kamu kerjakan menggunakan **Captcha Gambar** (bukan matematika atau emoji), script membutuhkan **API Key** dari penyedia layanan captcha. Ini berbayar, tapi sangat murah (sekitar **$0.5 - $1 per 1000 captcha**).

### 📝 Langkah-langkah:

1. **Daftar Akun** di salah satu provider berikut:
   - [Anti-Captcha](https://anti-captcha.com/) *(Rekomendasi)*
   - [2Captcha](https://2captcha.com/)
   - [AzCaptcha](http://azcaptcha.com/)

2. **Isi Saldo** di dashboard provider tersebut (minimal **$1**).

3. **Copy API Key** dari halaman *Dashboard* / *Settings* akun kamu.

4. **Buat file `apikey.txt`** di folder yang sama dengan `fullbot.py`.

5. **Isi file tersebut** dengan format `APIKEY|nama_provider`.

### 📌 Contoh isi file `apikey.txt`:

```bash
abcdef1234567890abcdef1234567890|anticaptcha
```

## 🛠️ Prasyaratan

Sebelum menjalankan script, pastikan kamu sudah menyiapkan:
1. **Python 3.8+** terinstall di perangkat (Termux/Linux/Windows).
2. **Koneksi Internet** yang stabil.
3. **Akun Telegram** aktif.
4. **Telegram API ID & API Hash** (Dapatkan gratis di [my.telegram.org](https://my.telegram.org)).
5. **API Key Captcha** (Opsional, untuk captcha gambar. Daftar di [AntiCaptcha](https://anti-captcha.com/) atau [2Captcha](https://2captcha.com/)).

---

## 🚀 Cara Instalasi (Semua Platform)

## Instalasi

### Termux (Android)

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/henarimualimin/autoreferraltelegrambot.git
cd autoreferraltelegrambot
python fullbot.py
```

Script akan mencoba memasang modul Python yang dibutuhkan secara otomatis saat pertama dijalankan.

Jika instalasi otomatis gagal, pasang dependensi berikut secara manual:

```bash
pip install telethon colorama requests faker emoji beautifulsoup4 func_timeout anticaptchaofficial
```

### Linux

```bash
sudo apt update
sudo apt install -y python3 python3-pip git
git clone https://github.com/henarimualimin/autoreferraltelegrambot.git
cd autoreferraltelegrambot
python3 fullbot.py
```

### Windows

1. Instal Python 3 dan Git.
2. Buka CMD atau PowerShell.
3. Jalankan:

```powershell
git clone https://github.com/henarimualimin/autoreferraltelegrambot.git
cd autoreferraltelegrambot
python fullbot.py
```

Jika modul belum terpasang:

```powershell
python -m pip install telethon colorama requests faker emoji beautifulsoup4 func_timeout anticaptchaofficial
```

## Menjalankan Program

Dari folder proyek, jalankan:

```bash
python fullbot.py
```

Pada Linux atau sebagian instalasi Termux, gunakan:

```bash
python3 fullbot.py
```

Menu utama menyediakan pilihan:

```text
1. Create Session Telegram
2. Auto Referral Telegram (Hajar Engine)
0. Exit
```

### Membuat sesi Telegram

1. Pilih menu `1`.
2. Masukkan nomor Telegram dengan kode negara, misalnya `+62xxxxxxxxxx`.
3. Masukkan kode OTP yang dikirim Telegram.
4. Jika diminta, masukkan kata sandi verifikasi dua langkah (2FA).
5. Sesi akan disimpan di folder `session/`, dan nomor akun dicatat di `list.txt`.

Jangan pernah membagikan kode OTP, kata sandi 2FA, atau file sesi kepada siapa pun.

## Struktur Folder

```text
autoreferraltelegrambot/
├── fullbot.py
├── session/
│   └── *.session
└── list.txt
```

Folder `session/` dan file `list.txt` dibuat saat program digunakan.

## Keamanan

- Jangan mengunggah file `*.session` ke GitHub atau membagikannya kepada orang lain.
- Jangan memasukkan OTP atau kata sandi 2FA ke situs atau aplikasi yang tidak tepercaya.
- Simpan API credentials dan token layanan secara privat.
- Gunakan akun sendiri dan hindari aktivitas yang dapat dianggap spam.
- Hentikan penggunaan jika Telegram menampilkan peringatan, pembatasan, atau `FloodWait`.

## Troubleshooting

**`ModuleNotFoundError`**

Pasang dependensi secara manual:

```bash
python -m pip install telethon colorama requests faker emoji beautifulsoup4 func_timeout anticaptchaofficial
```

**Tidak menerima kode OTP**

- Pastikan nomor telepon benar dan dapat menerima pesan atau panggilan Telegram.
- Periksa chat resmi Telegram dan perangkat lain yang sedang login.
- Jangan meminta kode berulang kali dalam waktu singkat.

**Sesi tidak dapat digunakan**

- Pastikan login berhasil dan file sesi tidak terhapus.
- Jangan gunakan file sesi secara bersamaan dari beberapa proses.
- Jika sesi diduga bocor, keluarkan sesi tersebut melalui pengaturan perangkat Telegram.

## Kredit

- Script: `@Yeniitaf | henari mualimin`
- Komunitas: `https://t.me/airdropdiggerid`

---

Gunakan dengan tanggung jawab. Pengguna bertanggung jawab atas penggunaan akun dan kepatuhan terhadap aturan Telegram maupun layanan pihak ketiga.
