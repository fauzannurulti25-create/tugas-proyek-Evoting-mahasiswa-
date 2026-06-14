"""
main.py
Program utama Sistem Simulasi E-Voting Pemilihan Ketua Organisasi Mahasiswa.
Menjalankan menu interaktif yang menghubungkan seluruh modul.
"""

from modul.pemilih import load_pemilih, tambah_pemilih, tampilkan_pemilih
from modul.calon import load_calon, tambah_calon, tampilkan_calon
from modul.voting import proses_voting
from modul.statistik import tampilkan_statistik
from modul.utils import clear_screen, pause


def tampilkan_menu():
    """Menampilkan menu utama program."""
    print("=" * 50)
    print("   SISTEM E-VOTING KETUA ORGANISASI MAHASISWA")
    print("=" * 50)
    print("1. Tambah Data Pemilih")
    print("2. Tampilkan Daftar Pemilih")
    print("3. Tambah Data Calon Ketua")
    print("4. Tampilkan Daftar Calon & Hasil Sementara")
    print("5. Mulai Voting")
    print("6. Tampilkan Statistik Pemilu")
    print("0. Keluar")
    print("=" * 50)


def main():
    """Fungsi utama: memuat data dan menjalankan loop menu."""
    data_pemilih = load_pemilih()
    data_calon = load_calon()

    while True:
        clear_screen()
        tampilkan_menu()
        pilihan = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            tambah_pemilih(data_pemilih)
        elif pilihan == "2":
            tampilkan_pemilih(data_pemilih)
        elif pilihan == "3":
            tambah_calon(data_calon)
        elif pilihan == "4":
            tampilkan_calon(data_calon)
        elif pilihan == "5":
            proses_voting(data_pemilih, data_calon)
        elif pilihan == "6":
            tampilkan_statistik(data_pemilih, data_calon)
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Sistem E-Voting. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih menu 0-6.")
            pause()


if __name__ == "__main__":
    main()
