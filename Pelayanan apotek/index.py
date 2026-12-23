"""Program utama: Sistem Pelayanan Apotek."""
import admin
import petugas
from database import siapkan_database
from tampilan import dekorasi, input_angka


def pilih_role():
    dekorasi()
    print("Selamat Datang di")
    print("Sistem Pelayanan Apotek")
    print("Cepat, tepat, dan tercatat dengan baik.")
    dekorasi()

    while True:
        role = input_angka(
            "Anda akan masuk sebagai?\n"
            "1. Admin\n"
            "2. Petugas\n"
            "3. Keluar\n"
            "Pilihan Anda : "
        )
        if role == 1:
            admin.login_admin()
        elif role == 2:
            petugas.menu_petugas()
        elif role == 3:
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Silahkan masukkan pilihan yang benar!")


if __name__ == "__main__":
    siapkan_database()
    pilih_role()