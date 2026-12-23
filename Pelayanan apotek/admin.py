"""Modul admin: login admin, pengelolaan data obat, laporan, dan uang kas."""
from obat import hapus_obat, tambah_obat, tampilkan_obat, ubah_obat
from tampilan import dekorasi, input_angka, input_teks
from transaksi import cari_transaksi_pasien, cek_uang_kas, muat_transaksi, tampilkan_transaksi

USERNAME_ADMIN = "admin"
PASSWORD_ADMIN = "admin#123"
BATAS_PERCOBAAN = 3


def menu_laporan():
    while True:
        pilihan = input_angka(
            "\nLaporan Transaksi\n"
            "1. Tampilkan semua transaksi\n"
            "2. Cari berdasarkan nama pasien\n"
            "3. Kembali\n"
            "Pilihan Anda : "
        )
        if pilihan == 1:
            tampilkan_transaksi(muat_transaksi())
        elif pilihan == 2:
            nama = input_teks("Nama pasien : ")
            tampilkan_transaksi(cari_transaksi_pasien(nama))
        elif pilihan == 3:
            break
        else:
            print("Silahkan masukkan pilihan yang benar!")


def menu_admin():
    dekorasi()
    print("Selamat datang di menu Admin")
    while True:
        dekorasi()
        pilihan = input_angka(
            "Silahkan pilih menu:\n"
            "1. Tampilkan Stok dan Harga Obat\n"
            "2. Tambah Obat\n"
            "3. Ubah Data Obat\n"
            "4. Hapus Obat\n"
            "5. Laporan Transaksi\n"
            "6. Cek Uang Kas\n"
            "7. Keluar\n"
            "Pilihan Anda : "
        )
        if pilihan == 1:
            tampilkan_obat()
        elif pilihan == 2:
            tambah_obat()
        elif pilihan == 3:
            ubah_obat()
        elif pilihan == 4:
            hapus_obat()
        elif pilihan == 5:
            menu_laporan()
        elif pilihan == 6:
            cek_uang_kas()
        elif pilihan == 7:
            print("Anda keluar dari menu admin.")
            break
        else:
            print("Silahkan masukkan pilihan yang benar!")


def login_admin():
    print("Anda memilih menu admin, pastikan ini benar Anda!")
    for percobaan in range(BATAS_PERCOBAAN):
        username = input("Username admin : ")
        password = input("Password admin :")
        if username == USERNAME_ADMIN and password == PASSWORD_ADMIN:
            menu_admin()
            return
        print("Username atau password salah.")
        sisa = BATAS_PERCOBAAN - percobaan - 1
        if sisa > 0:
            print(f"Anda memiliki {sisa} percobaan lagi.")
    print("Anda gagal login 3 kali. Kembali ke menu utama.")