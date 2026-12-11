# SISTEM KASIR & PELACAKAN LAUNDRY
from datetime import date, timedelta

LAYANAN = {
    "1": ("Cuci Kering Lipat", 7000, 2),
    "2": ("Cuci Setrika Reguler", 10000, 2),
    "3": ("Cuci Setrika Express", 15000, 1),
    "4": ("Setrika Saja", 6000, 1),
}
STATUS = ["Antrian", "Sedang Diproses", "Selesai"]
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]
daftar_pesanan = []


def rp(nominal):
    return f"Rp{nominal:,.0f}".replace(",", ".")


def tgl_indo(d):
    """Contoh hasil: Sabtu, 12 Desember 2026"""
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def sisa_waktu(p):
    """Keterangan sisa hari menuju estimasi selesai."""
    if p["status"] == STATUS[-1]:
        return "Cucian sudah selesai"
    sisa = (p["estimasi"] - date.today()).days
    if sisa > 1:
        return f"{sisa} hari lagi"
    if sisa == 1:
        return "Besok"
    if sisa == 0:
        return "Hari ini"
    return f"Terlambat {-sisa} hari"


def cari_pesanan(butuh_nama=False):
    if not daftar_pesanan:
        print("Belum ada data pesanan.")
        return None
    kode = input("Kode Order (contoh LD-001): ").strip().upper()
    nama = input(f"{'Nama Pemesan':<26}: ").strip().lower() if butuh_nama else None
    for p in daftar_pesanan:
        if p["kode"] == kode and (not butuh_nama or p["pelanggan"].lower() == nama):
            return p
    print("Pesanan tidak ditemukan.")
    return None


def tambah_pesanan():
    print("\n=== PENERIMAAN PAKAIAN & KASIR ===")
    nama = input("Nama Pelanggan: ").strip()
    if not nama:
        return print("Nama tidak boleh kosong. Dibatalkan.")

    print("\n--- Daftar Layanan ---")
    for k, (nm, hrg, est) in LAYANAN.items():
        print(f"{k}. {nm} - {rp(hrg)}/kg (Est. {est} hari)")

    kode_layanan = input("Pilih layanan (1-4): ").strip()
    if kode_layanan not in LAYANAN:
        return print("Kode layanan tidak valid. Dibatalkan.")

    try:
        berat = float(input("Berat cucian (kg): ").strip())
        if berat <= 0:
            raise ValueError
    except ValueError:
        return print("Berat harus angka > 0. Dibatalkan.")

    nm_layanan, harga, est_hari = LAYANAN[kode_layanan]
    subtotal = round(berat * harga)
    diskon = round(subtotal * 0.10) if berat >= 5 else 0
    total = subtotal - diskon
    kode = f"LD-{len(daftar_pesanan) + 1:03d}"

    tgl_masuk = date.today()
    tgl_estimasi = tgl_masuk + timedelta(days=est_hari)

    pesanan = {
        "kode": kode, "pelanggan": nama, "layanan": nm_layanan,
        "berat": berat, "total": total, "status": STATUS[0],
        "masuk": tgl_masuk, "estimasi": tgl_estimasi,
    }
    daftar_pesanan.append(pesanan)

    garis = "=" * 38
    ket_diskon = f"-{rp(diskon)} (10%)" if diskon else rp(0)
    print(f"\n{garis}\n{'STRUK LAUNDRY':^38}\n{garis}\n"
          f"{'Kode Order':<13}: {kode}\n"
          f"{'Pelanggan':<13}: {nama}\n"
          f"{'Layanan':<13}: {nm_layanan}\n"
          f"{'Berat':<13}: {berat} kg\n"
          f"{'Tgl Masuk':<13}: {tgl_indo(tgl_masuk)}\n"
          f"{'Est. Selesai':<13}: {tgl_indo(tgl_estimasi)}\n"
          f"{'-' * 38}\n"
          f"{'Subtotal':<13}: {rp(subtotal):>23}\n"
          f"{'Diskon':<13}: {ket_diskon:>23}\n"
          f"{'Total Bayar':<13}: {rp(total):>23}\n"
          f"{'-' * 38}\n"
          f"{'Status':<13}: {pesanan['status']}\n"
          f"{garis}\nPesanan berhasil dicatat!")


def lihat_semua_pesanan():
    print("\n=== DAFTAR PESANAN ===")
    if not daftar_pesanan:
        return print("Belum ada pesanan laundry.")
    for p in daftar_pesanan:
        print(f"[{p['kode']:<6}] {p['pelanggan']:<10.10} | {p['layanan']:<20} | {p['berat']:<3} kg | "
              f"{rp(p['total']):<10} | Est: {p['estimasi'].strftime('%d-%m-%Y')} | {p['status']}")


def lacak_pesanan():
    print("\n=== LACAK STATUS PESANAN ===")
    p = cari_pesanan()
    if p:
        info_layanan = f"Layanan : {p['layanan']} ({p['berat']} kg)"
        print(f"\nKode\t: {p['kode']:<30} | Pelanggan: {p['pelanggan']}\n"
              f"{info_layanan:<40} | Total: {rp(p['total'])}\n"
              f"Masuk\t: {tgl_indo(p['masuk'])}\n"
              f"Estimasi: {tgl_indo(p['estimasi'])} ({sisa_waktu(p)})\n"
              f"Status\t: {p['status']} (Alur: {' -> '.join(STATUS)})")


def update_status_pesanan():
    print("\n=== UPDATE PROSES CUCIAN ===")
    p = cari_pesanan(butuh_nama=True)
    if not p:
        return
    idx = STATUS.index(p["status"])
    if idx < len(STATUS) - 1:
        p["status"] = STATUS[idx + 1]
        print(f"Status {p['kode']} ({p['pelanggan']}) diperbarui menjadi: {p['status']}")
    else:
        print("Pesanan sudah berstatus 'Selesai'.")


def menu_utama():
    while True:
        print("\n=== SISTEM KASIR & PELACAKAN LAUNDRY ===\n"
              "1. Terima Cucian & Kasir\n"
              "2. Lihat Semua Pesanan\n"
              "3. Lacak Status Pesanan\n"
              "4. Update Status Cucian\n"
              "5. Keluar")
        pilih = input("Pilih menu (1-5): ").strip()
        if pilih == "1":
            tambah_pesanan()
        elif pilih == "2":
            lihat_semua_pesanan()
        elif pilih == "3":
            lacak_pesanan()
        elif pilih == "4":
            update_status_pesanan()
        elif pilih == "5":
            print("Terima kasih. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid (1-5).")


if __name__ == "__main__":
    menu_utama()