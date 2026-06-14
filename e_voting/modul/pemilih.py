"""
pemilih.py
Modul untuk mengelola data pemilih: tambah, lihat, dan validasi ID unik.
"""

from modul.utils import load_json, save_json, input_nonempty, pause

FILE_PEMILIH = "data/pemilih.json"


def load_pemilih():
    """Memuat seluruh data pemilih dari file JSON."""
    return load_json(FILE_PEMILIH)


def save_pemilih(data_pemilih):
    """Menyimpan data pemilih ke file JSON."""
    save_json(FILE_PEMILIH, data_pemilih)


def cari_pemilih(data_pemilih, id_pemilih):
    """Mencari pemilih berdasarkan ID. Mengembalikan dict atau None."""
    for p in data_pemilih:
        if p["id"].upper() == id_pemilih.upper():
            return p
    return None


def id_unik(data_pemilih, id_pemilih):
    """Mengecek apakah ID pemilih belum digunakan."""
    return cari_pemilih(data_pemilih, id_pemilih) is None


def tambah_pemilih(data_pemilih):
    """Menambahkan data pemilih baru dengan validasi ID unik."""
    print("\n=== TAMBAH PEMILIH BARU ===")

    while True:
        id_pemilih = input_nonempty("Masukkan ID Pemilih (contoh: PM006): ").upper()
        if id_unik(data_pemilih, id_pemilih):
            break
        print(f"ID '{id_pemilih}' sudah digunakan. Silakan masukkan ID lain.")

    nama = input_nonempty("Masukkan Nama Pemilih: ")
    jurusan = input_nonempty("Masukkan Jurusan: ").upper()

    pemilih_baru = {
        "id": id_pemilih,
        "nama": nama,
        "jurusan": jurusan,
        "sudah_memilih": False
    }

    data_pemilih.append(pemilih_baru)
    save_pemilih(data_pemilih)
    print(f"\nPemilih '{nama}' dengan ID '{id_pemilih}' berhasil ditambahkan.")
    pause()


def tampilkan_pemilih(data_pemilih):
    """Menampilkan seluruh data pemilih dalam bentuk tabel."""
    print("\n=== DAFTAR PEMILIH ===")

    if not data_pemilih:
        print("Belum ada data pemilih.")
        pause()
        return

    print(f"{'ID':<8}{'Nama':<20}{'Jurusan':<10}{'Status':<15}")
    print("-" * 53)

    for p in data_pemilih:
        status = "Sudah Memilih" if p["sudah_memilih"] else "Belum Memilih"
        print(f"{p['id']:<8}{p['nama']:<20}{p['jurusan']:<10}{status:<15}")

    pause()
