import socket
import time
from concurrent.futures import ThreadPoolExecutor

target = input("masukkan target (contoh 127.0.0.1): ")
port_awal = int(input("port awal: "))
port_akhir = int(input("port akhir: "))

# Pastikan target valid dan ubah ke IP sekali di awal
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print(f"[+] Target '{target}' tidak valid atau tidak ditemukan.")
    exit()

def scan_port(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        if sock.connect_ex((target_ip, port)) == 0:
            try:
                layanan = socket.getservbyport(port)
            except OSError:
                layanan = "tidak diketahui"
            return (port, layanan)
    return None


print(f"\n[*] Memulai scan {target} ({target_ip}) port {port_awal} - {port_akhir}...\n")
mulai = time.time()
hasil_terbuka = []

try:
    with ThreadPoolExecutor(max_workers=100) as executor:
        # Jalankan scan_port secara bersamaan untuk semua port
        for hasil in executor.map(scan_port, range(port_awal, port_akhir + 1)):
            if hasil is not None:
                port, layanan = hasil
                print(f"[+] Port {port:<5} : OPEN (layanan: {layanan})")
                hasil_terbuka.append(hasil)
except KeyboardInterrupt:
    print(f"\n[!] Scan dihentikan oleh user.")

durasi = time.time() - mulai
print(f"\n[*] Scan selesai dalam {durasi:.2f} detik. Ditemukan {len(hasil_terbuka)} port terbuka.")

# Simpan hasil ke file jika ada port yang terbuka
if hasil_terbuka:
    nama_file = f"hasil_{target_ip}.txt"
    with open(nama_file, "w") as file:
        file.write(f"Hasil Scan: {target} ({target_ip})\n")
        file.write(f"Rentang Port: {port_awal} - {port_akhir}\n")
        file.write(f"Durasi: {durasi:.2f} detik\n\n")
        for port, layanan in sorted(hasil_terbuka):
            file.write(f"Port {port:<5} : OPEN (layanan: {layanan})\n")
    print(f"[+] Hasil disimpan ke file: {nama_file}")