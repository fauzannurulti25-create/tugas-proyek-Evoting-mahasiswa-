"""
statistik.py
Modul untuk menghitung dan menampilkan statistik pemilu:
total pemilih, partisipasi, dan calon dengan suara terbanyak.
"""

from modul.utils import pause


def hitung_statistik(data_pemilih, data_calon):
    """Menghitung statistik dasar dari data pemilih dan calon."""
    total_pemilih = len(data_pemilih)
    sudah_memilih = sum(1 for p in data_pemilih if p["sudah_memilih"])

    if total_pemilih > 0:
        persentase = (sudah_memilih / total_pemilih) * 100
    else:
        persentase = 0.0

    total_suara = sum(c["jumlah_suara"] for c in data_calon)

    calon_teratas = None
    if data_calon:
        suara_max = max(c["jumlah_suara"] for c in data_calon)
        if suara_max > 0:
            # Bisa lebih dari satu calon dengan suara terbanyak (seri)
            calon_teratas = [c for c in data_calon if c["jumlah_suara"] == suara_max]

    return {
        "total_pemilih": total_pemilih,
        "sudah_memilih": sudah_memilih,
        "belum_memilih": total_pemilih - sudah_memilih,
        "persentase": persentase,
        "total_suara": total_suara,
        "calon_teratas": calon_teratas
    }


def tampilkan_statistik(data_pemilih, data_calon):
    """Menampilkan statistik pemilu secara lengkap."""
    print("\n=== STATISTIK PEMILU ===")

    stats = hitung_statistik(data_pemilih, data_calon)

    print(f"Total Pemilih       : {stats['total_pemilih']} orang")
    print(f"Sudah Memilih       : {stats['sudah_memilih']} orang")
    print(f"Belum Memilih       : {stats['belum_memilih']} orang")
    print(f"Persentase Partisipasi : {stats['persentase']:.2f}%")
    print(f"Total Suara Masuk   : {stats['total_suara']} suara")

    print("\nCalon dengan Suara Terbanyak:")
    if not stats["calon_teratas"]:
        print("  Belum ada suara yang masuk.")
    elif len(stats["calon_teratas"]) == 1:
        teratas = stats["calon_teratas"][0]
        print(f"  {teratas['nama']} ({teratas['id']}) dengan {teratas['jumlah_suara']} suara")
    else:
        print("  Terjadi seri antara:")
        for c in stats["calon_teratas"]:
            print(f"  - {c['nama']} ({c['id']}) dengan {c['jumlah_suara']} suara")

    pause()
