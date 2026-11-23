# ==========================================
# SISTEM KASIR & PELACAKAN LAUNDRY
# ==========================================

# 2. Dictionary untuk daftar layanan & harga per kg
LAYANAN_LAUNDRY = {
    "1": {"nama": "Cuci Kering Lipat", "harga_per_kg": 7000, "estimasi_hari": 2},
    "2": {"nama": "Cuci Setrika Reguler", "harga_per_kg": 10000, "estimasi_hari": 2},
    "3": {"nama": "Cuci Setrika Express", "harga_per_kg": 15000, "estimasi_hari": 1},
    "4": {"nama": "Setrika Saja", "harga_per_kg": 6000, "estimasi_hari": 1},
}

# Urutan status pelacakan cucian
URUTAN_STATUS = ["Antrian", "Sedang Diproses", "Selesai"]

# 2. List yang berisi dictionary tiap transaksi/pesanan
daftar_pesanan = []
nomor_urut = 1


# 1. Kumpulan Fungsi
def format_rupiah(nominal):
    """Mengubah angka menjadi format Rupiah sederhana, misal 20000 -> Rp20.000."""
    return f"Rp{nominal:,.0f}".replace(",", ".")


def tampilkan_menu_layanan():
    """Menampilkan pilihan paket laundry beserta tarifnya."""
    print("\n--- Daftar Layanan Laundry ---")
    for kode, info in LAYANAN_LAUNDRY.items():
        harga_fmt = format_rupiah(info["harga_per_kg"])
        print(f"{kode}. {info['nama']} - {harga_fmt}/kg (Est. {info['estimasi_hari']} hari)")


def tambah_pesanan():
    """Menerima data pakaian masuk, menghitung biaya kasir, dan menyimpannya."""
    global nomor_urut
    print("\n=== PENERIMAAN PAKAIAN & KASIR ===")
    nama_pelanggan = input("Nama Pelanggan: ").strip()

    # 4. Percabangan validasi nama
    if nama_pelanggan == "":
        print("Nama pelanggan tidak boleh kosong. Transaksi dibatalkan.")
        return

    tampilkan_menu_layanan()
    kode_layanan = input("Pilih kode layanan (1-4): ").strip()

    if kode_layanan not in LAYANAN_LAUNDRY:
        print("Kode layanan tidak valid. Transaksi dibatalkan.")
        return

    try:
        berat_kg = float(input("Berat cucian (kg, contoh 2.5): ").strip())
    except ValueError:
        print("Input berat harus berupa angka. Transaksi dibatalkan.")
        return

    if berat_kg <= 0:
        print("Berat cucian harus lebih dari 0 kg. Transaksi dibatalkan.")
        return

    layanan = LAYANAN_LAUNDRY[kode_layanan]
    subtotal = int(round(berat_kg * layanan["harga_per_kg"]))

    # Aturan diskon sederhana berdasarkan berat cucian (>= 5 kg diskon 10%)
    if berat_kg >= 5:
        diskon = int(round(subtotal * 0.10))
        keterangan_diskon = "Diskon 10% (min. 5 kg)"
    else:
        diskon = 0
        keterangan_diskon = "Tidak ada diskon"

    total_bayar = subtotal - diskon
    kode_order = f"LD-{nomor_urut:03d}"
    nomor_urut += 1

    pesanan_baru = {
        "kode": kode_order,
        "pelanggan": nama_pelanggan,
        "layanan": layanan["nama"],
        "berat_kg": berat_kg,
        "subtotal": subtotal,
        "diskon": diskon,
        "total_bayar": total_bayar,
        "status": "Antrian",
    }

    daftar_pesanan.append(pesanan_baru)

    print("\n--- Struk Ringkas Kasir ---")
    print(f"Kode Order   : {kode_order}")
    print(f"Pelanggan    : {nama_pelanggan}")
    print(f"Layanan      : {layanan['nama']} ({berat_kg} kg)")
    print(f"Subtotal     : {format_rupiah(subtotal)}")
    print(f"Promo/Diskon : {keterangan_diskon} (-{format_rupiah(diskon)})")
    print(f"Total Bayar  : {format_rupiah(total_bayar)}")
    print(f"Status Awal  : {pesanan_baru['status']}")
    print("Pesanan berhasil dicatat!")


def lihat_semua_pesanan():
    """Menampilkan seluruh daftar pesanan yang tersimpan."""
    print("\n=== DAFTAR SEMUA PESANAN ===")
    if not daftar_pesanan:
        print("Belum ada pesanan laundry yang masuk.")
        return

    # 3. Perulangan for untuk menampilkan tiap pesanan
    for item in daftar_pesanan:
        print(
            f"[{item['kode']}] {item['pelanggan']} | {item['layanan']} "
            f"| {item['berat_kg']} kg | Total: {format_rupiah(item['total_bayar'])} "
            f"| Status: {item['status']}"
        )


def lacak_pesanan():
    """Mencari dan menampilkan detail status satu pesanan berdasarkan kode."""
    print("\n=== LACAK STATUS PESANAN ===")
    if not daftar_pesanan:
        print("Belum ada data pesanan untuk dilacak.")
        return

    kode_cari = input("Masukkan Kode Order (contoh LD-001): ").strip().upper()
    ditemukan = None

    for item in daftar_pesanan:
        if item["kode"] == kode_cari:
            ditemukan = item
            break

    if ditemukan is None:
        print(f"Pesanan dengan kode '{kode_cari}' tidak ditemukan.")
    else:
        print("\n--- Detail Pelacakan ---")
        print(f"Kode Order : {ditemukan['kode']}")
        print(f"Pelanggan  : {ditemukan['pelanggan']}")
        print(f"Layanan    : {ditemukan['layanan']} ({ditemukan['berat_kg']} kg)")
        print(f"Total Bayar: {format_rupiah(ditemukan['total_bayar'])}")
        print(f"Status Saat Ini: {ditemukan['status']}")

        # Tampilkan alur proses
        alur = " -> ".join(URUTAN_STATUS)
        print(f"Alur Proses: {alur}")


def update_status_pesanan():
    """Memperbarui status proses cucian dari Antrian -> Sedang Diproses -> Selesai."""
    print("\n=== UPDATE PROSES CUCIAN ===")
    if not daftar_pesanan:
        print("Belum ada pesanan yang bisa diupdate.")
        return

    kode_cari = input("Masukkan Kode Order (contoh LD-001): ").strip().upper()
    nama_cari = input("Masukkan Nama Pemesan: ").strip().lower()

    target = None
    for item in daftar_pesanan:
        if item["kode"] == kode_cari and item["pelanggan"].lower() == nama_cari:
            target = item
            break

    if target is None:
        print(f"Pesanan dengan kode '{kode_cari}' atas nama '{nama_cari.title()}' tidak ditemukan.")
        return

    status_sekarang = target["status"]
    print(f"Pesanan {target['kode']} ({target['pelanggan']}) saat ini berstatus: {status_sekarang}")

    if status_sekarang == "Antrian":
        target["status"] = "Sedang Diproses"
        print("Status diperbarui menjadi: Sedang Diproses")
    elif status_sekarang == "Sedang Diproses":
        target["status"] = "Selesai"
        print("Status diperbarui menjadi: Selesai (pakaian siap diambil!)")
    else:
        print("Pesanan sudah berstatus 'Selesai'. Tidak ada tahap proses berikutnya.")


def menu_utama():
    """Menjalankan loop menu utama hingga pengguna memilih keluar."""
    # 3. Perulangan while untuk menu utama
    while True:
        print("\n==========================================")
        print("   SISTEM KASIR & PELACAKAN LAUNDRY")
        print("==========================================")
        print("1. Terima Cucian & Hitung Kasir")
        print("2. Lihat Semua Pesanan")
        print("3. Lacak Status Pesanan (by Kode)")
        print("4. Update Status Proses Cucian")
        print("5. Keluar")
        print("==========================================")

        pilihan = input("Pilih menu (1-5): ").strip()

        # 4. Percabangan if-elif-else untuk navigasi menu
        if pilihan == "1":
            tambah_pesanan()
        elif pilihan == "2":
            lihat_semua_pesanan()
        elif pilihan == "3":
            lacak_pesanan()
        elif pilihan == "4":
            update_status_pesanan()
        elif pilihan == "5":
            print("\nTerima kasih telah menggunakan Sistem Kasir & Pelacakan Laundry. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak tersedia. Silakan masukkan angka 1 sampai 5.")


if __name__ == "__main__":
    menu_utama()