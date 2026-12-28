# Python Multithreaded Port Scanner

Tool port scanner sederhana berbasis Python untuk mempelajari dasar jaringan komputer (TCP/IP), socket programming, dan multithreading.

## Fitur
- Validasi target dan resolusi nama domain ke IP
- Scan rentang port menggunakan `ThreadPoolExecutor` (multithreading)
- Menampilkan estimasi nama layanan standar
- Menghitung durasi scan dan menyimpan hasil ke file `.txt`

## Cara Menjalankan
```bash
python3 scanner.py
```
- Masukkan target alamat IP atau nama domain (contoh: `127.0.0.1`),
- Masukkan port awal yang ingin diperiksa,
- Masukkan port akhir yang ingin diperiksa.

## Teknologi
- Python 3 (`socket`, `time`, `concurrent.futures`)

## Disclaimer
Tool ini dibuat **khusus untuk tujuan edukasi dan pembelajaran** serta pengujian pada sistem/jaringan milik sendiri (seperti `localhost` atau lab legal). Penggunaan tanpa izin pada sistem milik orang lain adalah tindakan ilegal yang dapat melanggar hukum dan kebijakan keamanan jaringan.