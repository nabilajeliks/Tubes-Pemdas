"""Modul database: mengatur lokasi file teks yang dipakai sebagai basis data."""
import os

FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Database")
FILE_OBAT = os.path.join(FOLDER_DATA, "obat.txt")
FILE_TRANSAKSI = os.path.join(FOLDER_DATA, "transaksi.txt")
FILE_UANG_KAS = os.path.join(FOLDER_DATA, "uangKas.txt")

# Data contoh: [nama, harga satuan, stok]
DATA_AWAL = [
    ["Paracetamol 500 mg", 5000, 100],
    ["Amoxicillin 500 mg", 7000, 50],
    ["Vitamin C 500 mg", 1500, 80],
    ["Antasida", 8000, 8],
    ["Obat Batuk Sirup", 19000, 20],
]


def siapkan_database():
    """Membuat folder dan file data jika belum ada."""
    os.makedirs(FOLDER_DATA, exist_ok=True)

    if not os.path.exists(FILE_OBAT):
        with open(FILE_OBAT, "w", encoding="utf-8") as file:
            for nama, harga, stok in DATA_AWAL:
                file.write(f"{nama}|{harga}|{stok}\n")

    if not os.path.exists(FILE_TRANSAKSI):
        with open(FILE_TRANSAKSI, "w", encoding="utf-8"):
            pass

    if not os.path.exists(FILE_UANG_KAS):
        with open(FILE_UANG_KAS, "w", encoding="utf-8") as file:
            file.write("0")