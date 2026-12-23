"""Modul obat: pengelolaan data obat (nama, harga, stok)."""
from database import FILE_OBAT
from tampilan import dekorasi, format_rupiah, garis, input_angka, input_teks, konfirmasi

BATAS_STOK_MENIPIS = 10


def muat_obat():
    """Membaca file obat dan mengembalikan list of dictionary."""
    daftar = []
    with open(FILE_OBAT, "r", encoding="utf-8") as file:
        for baris in file:
            bagian = baris.strip().split("|")
            if len(bagian) != 3 or not bagian[1].isdigit() or not bagian[2].isdigit():
                continue
            daftar.append({"nama": bagian[0], "harga": int(bagian[1]), "stok": int(bagian[2])})
    return daftar


def simpan_obat(daftar):
    """Menulis ulang seluruh data obat ke file."""
    with open(FILE_OBAT, "w", encoding="utf-8") as file:
        for obat in daftar:
            file.write(f"{obat['nama']}|{obat['harga']}|{obat['stok']}\n")


def cari_obat(daftar, nama):
    """Mencari obat berdasarkan nama (tidak membedakan huruf besar/kecil)."""
    for obat in daftar:
        if obat["nama"].lower() == nama.lower():
            return obat
    return None


def status_stok(stok):
    if stok == 0:
        return "Habis"
    if stok <= BATAS_STOK_MENIPIS:
        return "Menipis"
    return "Aman"


def tampilkan_obat():
    """Menampilkan seluruh obat dalam bentuk tabel."""
    daftar = muat_obat()
    dekorasi()
    print(f"{'No':<4}{'Nama Obat':<30}{'Harga':>12}{'Stok':>8}   Status")
    garis()
    if not daftar:
        print("Belum ada data obat.")
    for nomor, obat in enumerate(daftar, start=1):
        print(
            f"{nomor:<4}{obat['nama']:<30}{format_rupiah(obat['harga']):>12}"
            f"{obat['stok']:>8}   {status_stok(obat['stok'])}"
        )
    dekorasi()
    return daftar


def tambah_obat():
    print("\nTambah Obat Baru")
    daftar = muat_obat()
    nama = input_teks("Nama obat : ")
    if cari_obat(daftar, nama):
        print("Obat sudah ada. Gunakan menu Ubah Data Obat untuk mengubah harga atau stok.")
        return
    harga = input_angka("Harga satuan (Rp) : ", minimum=1)
    stok = input_angka("Jumlah stok : ", minimum=0)
    daftar.append({"nama": nama, "harga": harga, "stok": stok})
    simpan_obat(daftar)
    print(f"Obat {nama} berhasil ditambahkan.")


def ubah_obat():
    print("\nUbah Data Obat")
    daftar = tampilkan_obat()
    if not daftar:
        return
    nama = input_teks("Nama obat yang ingin diubah : ")
    obat = cari_obat(daftar, nama)
    if obat is None:
        print("Obat tidak ditemukan.")
        return

    print(f"Obat terpilih : {obat['nama']} | {format_rupiah(obat['harga'])} | stok {obat['stok']}")
    pilihan = input_angka(
        "1. Ubah nama\n2. Ubah harga\n3. Ubah jumlah stok\n4. Batal\nPilihan Anda : "
    )
    if pilihan == 1:
        nama_baru = input_teks("Nama baru : ")
        lain = cari_obat(daftar, nama_baru)
        if lain is not None and lain is not obat:
            print("Nama tersebut sudah dipakai obat lain.")
            return
        obat["nama"] = nama_baru
    elif pilihan == 2:
        obat["harga"] = input_angka("Harga baru (Rp) : ", minimum=1)
    elif pilihan == 3:
        obat["stok"] = input_angka("Jumlah stok baru : ", minimum=0)
    elif pilihan == 4:
        print("Perubahan dibatalkan.")
        return
    else:
        print("Pilihan tidak valid.")
        return
    simpan_obat(daftar)
    print("Data obat berhasil diubah.")


def hapus_obat():
    print("\nHapus Obat")
    daftar = tampilkan_obat()
    if not daftar:
        return
    nama = input_teks("Nama obat yang ingin dihapus : ")
    obat = cari_obat(daftar, nama)
    if obat is None:
        print("Obat tidak ditemukan.")
        return
    if konfirmasi(f"Yakin menghapus {obat['nama']}?"):
        daftar.remove(obat)
        simpan_obat(daftar)
        print("Obat berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def kurangi_stok(keranjang):
    """Mengurangi stok semua obat di keranjang.

    Semua item diperiksa dulu. Jika ada yang tidak cukup, tidak ada stok
    yang berubah dan fungsi mengembalikan False.
    """
    daftar = muat_obat()
    for item in keranjang:
        obat = cari_obat(daftar, item["nama"])
        if obat is None or item["jumlah"] > obat["stok"]:
            return False
    for item in keranjang:
        obat = cari_obat(daftar, item["nama"])
        obat["stok"] -= item["jumlah"]
    simpan_obat(daftar)
    return True