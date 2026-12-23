"""Modul layanan: pelayanan resep dan penjualan obat bebas, lengkap dengan pembayaran."""
from datetime import datetime

from obat import cari_obat, kurangi_stok, muat_obat, tampilkan_obat
from tampilan import dekorasi, format_rupiah, garis, input_angka, input_teks, konfirmasi
from transaksi import (
    catat_transaksi, cetak_struk, hitung_total, nomor_berikutnya, tambah_uang_kas,
)


def jumlah_di_keranjang(keranjang, nama):
    for item in keranjang:
        if item["nama"] == nama:
            return item["jumlah"]
    return 0


def isi_keranjang(resep):
    """Meminta petugas memasukkan obat satu per satu. Stok diperiksa di setiap langkah."""
    keranjang = []
    tampilkan_obat()
    while True:
        nama = input_teks("Nama obat : ")
        obat = cari_obat(muat_obat(), nama)
        if obat is None:
            print("Obat tidak ditemukan.")
        else:
            jumlah = input_angka("Jumlah : ", minimum=1)
            tersedia = obat["stok"] - jumlah_di_keranjang(keranjang, obat["nama"])
            if jumlah > tersedia:
                print(f"Stok {obat['nama']} tidak cukup. Tersedia: {tersedia}.")
            else:
                ada = None
                for item in keranjang:
                    if item["nama"] == obat["nama"]:
                        ada = item
                if ada is not None:
                    ada["jumlah"] += jumlah
                else:
                    aturan = "-"
                    if resep:
                        aturan = input_teks("Aturan pakai (contoh: 3x1 sesudah makan) : ")
                    keranjang.append(
                        {"nama": obat["nama"], "jumlah": jumlah, "harga": obat["harga"], "aturan": aturan}
                    )
                print(f"{obat['nama']} x{jumlah} dimasukkan ke daftar.")
        if not konfirmasi("Tambah obat lain?"):
            break
    return keranjang


def tampilkan_keranjang(keranjang):
    garis(60)
    for item in keranjang:
        subtotal = item["jumlah"] * item["harga"]
        print(f"- {item['nama']} x{item['jumlah']} = {format_rupiah(subtotal)}")
    garis(60)
    print(f"Total bayar: {format_rupiah(hitung_total(keranjang))}")
    garis(60)


def minta_pembayaran(total):
    """Mengembalikan uang yang diterima, atau None jika pembayaran dibatalkan."""
    while True:
        bayar = input_angka("Uang diterima (Rp, ketik 0 untuk batal) : ", minimum=0)
        if bayar == 0:
            return None
        if bayar < total:
            print(f"Uang kurang {format_rupiah(total - bayar)}.")
            continue
        return bayar


def selesaikan_transaksi(jenis, pasien, dokter, keranjang):
    if not keranjang:
        print("Tidak ada obat yang dipilih. Transaksi dibatalkan.")
        return

    total = hitung_total(keranjang)
    print("\nRincian Pesanan")
    tampilkan_keranjang(keranjang)

    bayar = minta_pembayaran(total)
    if bayar is None:
        print("Transaksi dibatalkan.")
        return

    if not kurangi_stok(keranjang):
        print("Stok berubah dan tidak mencukupi. Transaksi dibatalkan.")
        return

    nomor = nomor_berikutnya()
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    catat_transaksi(nomor, waktu, jenis, pasien, dokter, keranjang)
    tambah_uang_kas(total)
    print()
    cetak_struk(nomor, waktu, jenis, pasien, dokter, keranjang, total, bayar, bayar - total)


def layani_resep():
    dekorasi()
    print("Pelayanan Resep Dokter")
    pasien = input_teks("Nama pasien : ")
    dokter = input_teks("Nama dokter penulis resep : ")
    keranjang = isi_keranjang(resep=True)
    selesaikan_transaksi("Resep", pasien, dokter, keranjang)


def penjualan_bebas():
    dekorasi()
    print("Penjualan Obat Bebas (tanpa resep)")
    pembeli = input_teks("Nama pembeli : ")
    keranjang = isi_keranjang(resep=False)
    selesaikan_transaksi("Obat Bebas", pembeli, "-", keranjang)