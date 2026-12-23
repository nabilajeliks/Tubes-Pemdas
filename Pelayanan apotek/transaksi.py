"""Modul transaksi: pencatatan transaksi, struk, laporan, dan uang kas."""
from database import FILE_TRANSAKSI, FILE_UANG_KAS
from tampilan import dekorasi, format_rupiah, garis


def hitung_total(keranjang):
    total = 0
    for item in keranjang:
        total += item["jumlah"] * item["harga"]
    return total


def muat_transaksi():
    """Membaca file transaksi dan mengelompokkan barisnya per nomor transaksi."""
    daftar = []
    indeks = {}
    with open(FILE_TRANSAKSI, "r", encoding="utf-8") as file:
        for baris in file:
            bagian = baris.strip().split("|")
            if len(bagian) != 9 or not bagian[6].isdigit() or not bagian[7].isdigit():
                continue
            nomor, waktu, jenis, pasien, dokter, nama, jumlah, harga, aturan = bagian
            if nomor not in indeks:
                transaksi = {
                    "nomor": nomor, "waktu": waktu, "jenis": jenis,
                    "pasien": pasien, "dokter": dokter, "item": [], "total": 0,
                }
                indeks[nomor] = transaksi
                daftar.append(transaksi)
            transaksi = indeks[nomor]
            transaksi["item"].append(
                {"nama": nama, "jumlah": int(jumlah), "harga": int(harga), "aturan": aturan}
            )
            transaksi["total"] += int(jumlah) * int(harga)
    return daftar


def nomor_berikutnya():
    return f"TRX{len(muat_transaksi()) + 1:04d}"


def catat_transaksi(nomor, waktu, jenis, pasien, dokter, keranjang):
    """Menyimpan satu baris per obat untuk transaksi ini."""
    with open(FILE_TRANSAKSI, "a", encoding="utf-8") as file:
        for item in keranjang:
            file.write(
                f"{nomor}|{waktu}|{jenis}|{pasien}|{dokter}|"
                f"{item['nama']}|{item['jumlah']}|{item['harga']}|{item['aturan']}\n"
            )


def cari_transaksi_pasien(nama):
    hasil = []
    for transaksi in muat_transaksi():
        if nama.lower() in transaksi["pasien"].lower():
            hasil.append(transaksi)
    return hasil


def tampilkan_transaksi(daftar):
    dekorasi()
    if not daftar:
        print("Tidak ada transaksi.")
        dekorasi()
        return
    pendapatan = 0
    for transaksi in daftar:
        print(
            f"{transaksi['nomor']} | {transaksi['waktu']} | {transaksi['jenis']} | "
            f"Pasien: {transaksi['pasien']} | Dokter: {transaksi['dokter']}"
        )
        for item in transaksi["item"]:
            print(f"   - {item['nama']} x{item['jumlah']} @ {format_rupiah(item['harga'])}")
        print(f"   Total: {format_rupiah(transaksi['total'])}")
        garis()
        pendapatan += transaksi["total"]
    print(f"Jumlah transaksi : {len(daftar)}")
    print(f"Total penjualan  : {format_rupiah(pendapatan)}")
    dekorasi()


def muat_uang_kas():
    with open(FILE_UANG_KAS, "r", encoding="utf-8") as file:
        teks = file.read().strip()
    return int(teks) if teks.isdigit() else 0


def tambah_uang_kas(jumlah):
    total = muat_uang_kas() + jumlah
    with open(FILE_UANG_KAS, "w", encoding="utf-8") as file:
        file.write(str(total))
    return total


def cek_uang_kas():
    print(f"Total uang kas apotek saat ini: {format_rupiah(muat_uang_kas())}")


def cetak_struk(nomor, waktu, jenis, pasien, dokter, keranjang, total, bayar, kembali):
    dekorasi(60)
    print("STRUK PELAYANAN APOTEK".center(60))
    garis(60)
    print(f"No. Transaksi : {nomor}")
    print(f"Waktu         : {waktu}")
    print(f"Jenis         : {jenis}")
    print(f"Pasien        : {pasien}")
    if dokter != "-":
        print(f"Dokter        : {dokter}")
    garis(60)
    for item in keranjang:
        subtotal = item["jumlah"] * item["harga"]
        print(f"{item['nama']}")
        print(f"   {item['jumlah']} x {format_rupiah(item['harga'])}".ljust(40) + format_rupiah(subtotal).rjust(20))
        if item["aturan"] != "-":
            print(f"   Aturan pakai: {item['aturan']}")
    garis(60)
    print("Total".ljust(40) + format_rupiah(total).rjust(20))
    print("Tunai".ljust(40) + format_rupiah(bayar).rjust(20))
    print("Kembali".ljust(40) + format_rupiah(kembali).rjust(20))
    dekorasi(60)
    print("Terima kasih. Semoga lekas sembuh.".center(60))