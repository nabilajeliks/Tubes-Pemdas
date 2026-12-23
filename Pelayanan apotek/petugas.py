"""Modul petugas: menu pelayanan untuk petugas apotek."""
from layanan import layani_resep, penjualan_bebas
from obat import tampilkan_obat
from tampilan import dekorasi, input_angka


def menu_petugas():
    dekorasi()
    print("Selamat datang, Petugas Apotek")
    while True:
        dekorasi()
        pilihan = input_angka(
            "Silahkan pilih menu:\n"
            "1. Cek Stok dan Harga Obat\n"
            "2. Layani Resep Dokter\n"
            "3. Penjualan Obat Bebas\n"
            "4. Keluar\n"
            "Pilihan Anda : "
        )
        if pilihan == 1:
            tampilkan_obat()
        elif pilihan == 2:
            layani_resep()
        elif pilihan == 3:
            penjualan_bebas()
        elif pilihan == 4:
            print("Anda keluar dari menu petugas.")
            break
        else:
            print("Silahkan masukkan pilihan yang benar!")