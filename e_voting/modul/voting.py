"""
voting.py
Modul untuk menjalankan proses voting: validasi pemilih & calon,
mencegah voting ganda, dan memperbarui jumlah suara.
"""

from modul.pemilih import cari_pemilih, save_pemilih
from modul.calon import cari_calon, save_calon, tampilkan_calon
from modul.utils import input_nonempty, pause


def proses_voting(data_pemilih, data_calon):
    """Menjalankan satu sesi voting dengan validasi lengkap."""
    print("\n=== PROSES VOTING ===")

    if not data_pemilih:
        print("Belum ada data pemilih. Tambahkan pemilih terlebih dahulu.")
        pause()
        return

    if not data_calon:
        print("Belum ada data calon. Tambahkan calon terlebih dahulu.")
        pause()
        return

    # Tampilkan daftar calon agar pemilih bisa memilih
    print("\nDaftar Calon:")
    for c in data_calon:
        print(f"  [{c['id']}] {c['nama']} - {c['visi']}")

    # 1. Validasi ID pemilih
    id_pemilih = input_nonempty("\nMasukkan ID Pemilih Anda: ").upper()
    pemilih = cari_pemilih(data_pemilih, id_pemilih)

    if pemilih is None:
        print(f"ID Pemilih '{id_pemilih}' tidak ditemukan.")
        pause()
        return

    # 2. Cek apakah sudah memilih
    if pemilih["sudah_memilih"]:
        print(f"Pemilih '{pemilih['nama']}' sudah melakukan voting sebelumnya.")
        print("Setiap pemilih hanya dapat memilih satu kali.")
        pause()
        return

    # 3. Validasi ID calon
    id_calon = input_nonempty("Masukkan ID Calon yang Anda pilih: ").upper()
    calon = cari_calon(data_calon, id_calon)

    if calon is None:
        print(f"ID Calon '{id_calon}' tidak ditemukan.")
        pause()
        return

    # 4. Konfirmasi
    konfirmasi = input(
        f"Anda akan memilih '{calon['nama']}'. Konfirmasi? (y/n): "
    ).strip().lower()

    if konfirmasi != "y":
        print("Voting dibatalkan.")
        pause()
        return

    # 5. Update jumlah suara dan status pemilih
    calon["jumlah_suara"] += 1
    pemilih["sudah_memilih"] = True

    save_pemilih(data_pemilih)
    save_calon(data_calon)

    print(f"\nTerima kasih, {pemilih['nama']}! Suara Anda untuk '{calon['nama']}' telah tercatat.")
    pause()
