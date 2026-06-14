"""
calon.py
Modul untuk mengelola data calon ketua: tambah, lihat, dan validasi ID unik.
"""

from modul.utils import load_json, save_json, input_nonempty, pause

FILE_CALON = "data/calon.json"


def load_calon():
    """Memuat seluruh data calon dari file JSON."""
    return load_json(FILE_CALON)


def save_calon(data_calon):
    """Menyimpan data calon ke file JSON."""
    save_json(FILE_CALON, data_calon)


def cari_calon(data_calon, id_calon):
    """Mencari calon berdasarkan ID. Mengembalikan dict atau None."""
    for c in data_calon:
        if c["id"].upper() == id_calon.upper():
            return c
    return None


def id_unik(data_calon, id_calon):
    """Mengecek apakah ID calon belum digunakan."""
    return cari_calon(data_calon, id_calon) is None


def tambah_calon(data_calon):
    """Menambahkan data calon ketua baru dengan validasi ID unik."""
    print("\n=== TAMBAH CALON KETUA BARU ===")

    while True:
        id_calon = input_nonempty("Masukkan ID Calon (contoh: CL004): ").upper()
        if id_unik(data_calon, id_calon):
            break
        print(f"ID '{id_calon}' sudah digunakan. Silakan masukkan ID lain.")

    nama = input_nonempty("Masukkan Nama Calon: ")
    visi = input_nonempty("Masukkan Visi Misi: ")

    calon_baru = {
        "id": id_calon,
        "nama": nama,
        "visi": visi,
        "jumlah_suara": 0
    }

    data_calon.append(calon_baru)
    save_calon(data_calon)
    print(f"\nCalon '{nama}' dengan ID '{id_calon}' berhasil ditambahkan.")
    pause()


def tampilkan_calon(data_calon):
    """Menampilkan seluruh data calon beserta jumlah suara."""
    print("\n=== DAFTAR CALON KETUA & HASIL SEMENTARA ===")

    if not data_calon:
        print("Belum ada data calon.")
        pause()
        return

    print(f"{'ID':<8}{'Nama':<20}{'Visi Misi':<40}{'Suara':<6}")
    print("-" * 74)

    for c in data_calon:
        visi_singkat = c["visi"] if len(c["visi"]) <= 38 else c["visi"][:35] + "..."
        print(f"{c['id']:<8}{c['nama']:<20}{visi_singkat:<40}{c['jumlah_suara']:<6}")

    pause()
