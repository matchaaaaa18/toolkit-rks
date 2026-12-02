# Nama: Muhammad Rama Fadillah | NIM: 4332601018 | Kelas: RKS 1A Pagi

import hashlib
import os

# Fungsi hash berkas dari Pekan IX
def hitung_hash(nama_file):
    with open(nama_file, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

# Soal 1
def cek_integritas():
    nama_file = input("Nama berkas: ").strip()
    try:
        hash_sekarang = hitung_hash(nama_file)
    except FileNotFoundError:
        print(f"Berkas {nama_file} tidak ditemukan.")
        return

    nama_baseline = f"baseline-{os.path.basename(nama_file)}"

    if not os.path.exists(nama_baseline):
        with open(nama_baseline, "w") as f:
            f.write(hash_sekarang)
        print(f"Baseline disimpan ke {nama_baseline}")
    else:
        with open(nama_baseline) as f:
            baseline_tersimpan = f.read().strip()

        if hash_sekarang == baseline_tersimpan:
            print(f"AMAN: {nama_file} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama_file} berubah dari baseline!")


# Soal 3
def muat_data(nama_file="ports.txt"):
    daftar_port = []
    try:
        with open(nama_file) as f:
            for baris in f:
                baris = baris.strip()
                if baris:
                    daftar_port.append(baris)
    except FileNotFoundError:
        print(f"{nama_file} tidak ada, mulai dengan data kosong.")
    return daftar_port

def cek_port(daftar_port):
    if not daftar_port:
        print("Belum ada port untuk dicek.")
        return

    for item in daftar_port:
        try:
            port = int(item)
            if 1 <= port <= 65535:
                print(f"Port {port}: VALID")
            else:
                print(f"Port {port}: TIDAK VALID (di luar rentang 1-65535)")
        except ValueError:
            print(f"Port '{item}': TIDAK VALID (bukan angka)")

def simpan_port_valid(daftar_port):
    if not daftar_port:
        print("Belum ada port untuk disimpan.")
        return

    valid = []
    for item in daftar_port:
        try:
            port = int(item)
            if 1 <= port <= 65535:
                valid.append(port)
        except ValueError:
            continue

    with open("valid.txt", "w") as f:
        for port in valid:
            f.write(str(port) + "\n")
    print("Port valid disimpan ke valid.txt:", valid)

# Program utama
def main():
    data_ports = muat_data("ports.txt")

    while True:
        pilihan = input("Pilih [1/2/3/0]: ").strip()

        if pilihan == "1":
            cek_port(data_ports)
        elif pilihan == "2":
            simpan_port_valid(data_ports)
        elif pilihan == "3":
            cek_integritas()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()