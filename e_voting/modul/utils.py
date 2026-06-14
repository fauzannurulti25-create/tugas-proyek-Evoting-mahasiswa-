"""
utils.py
Modul utilitas: fungsi bantu untuk load/save data JSON dan input dengan validasi.
"""

import json
import os


def load_json(filepath):
    """Memuat data dari file JSON. Mengembalikan list kosong jika file tidak ditemukan."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_json(filepath, data):
    """Menyimpan data ke file JSON dengan format rapi."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def input_nonempty(prompt):
    """Meminta input teks yang tidak boleh kosong."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input tidak boleh kosong. Silakan coba lagi.")


def pause():
    """Menahan tampilan sampai pengguna menekan Enter."""
    input("\nTekan Enter untuk lanjut...")


def clear_screen():
    """Membersihkan tampilan terminal."""
    os.system("cls" if os.name == "nt" else "clear")
