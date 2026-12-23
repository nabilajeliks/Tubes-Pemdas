"""Modul tampilan: fungsi bantu untuk dekorasi teks, format uang, dan validasi input."""


def dekorasi(panjang=70):
    print("=" * panjang)


def garis(panjang=70):
    print("-" * panjang)


def format_rupiah(angka):
    """Contoh: 15000 -> Rp15.000"""
    return "Rp" + f"{angka:,}".replace(",", ".")


def input_angka(pesan, minimum=0):
    """Meminta angka bulat sampai pengguna memasukkan nilai yang valid."""
    while True:
        teks = input(pesan).strip()
        try:
            angka = int(teks)
        except ValueError:
            print("Masukkan angka yang valid.")
            continue
        if angka < minimum:
            print(f"Angka tidak boleh kurang dari {minimum}.")
            continue
        return angka


def input_teks(pesan):
    """Meminta teks yang tidak kosong dan tidak memuat karakter '|'."""
    while True:
        teks = input(pesan).strip()
        if not teks:
            print("Input tidak boleh kosong.")
            continue
        if "|" in teks:
            print("Karakter '|' tidak boleh dipakai.")
            continue
        return teks


def konfirmasi(pesan):
    """Mengembalikan True jika pengguna menjawab y, False jika n."""
    while True:
        jawab = input(f"{pesan} (y/n): ").strip().lower()
        if jawab == "y":
            return True
        if jawab == "n":
            return False
        print("Ketik y atau n.")