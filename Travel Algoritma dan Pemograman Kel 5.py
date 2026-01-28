# ===============================
# IMPORT MODULE
# ===============================
from datetime import datetime


# ==================================
# FUNGSI HITUNG BIAYA PERJALANAN
# ==================================
def hitung_biaya(jarak, kendaraan, pp=False, hari=""):
    tarif_kendaraan = {
        "Mobil": 2000,
        "Elf": 2500,
        "Bus": 3000
    }

    total = jarak * tarif_kendaraan[kendaraan]

    if pp:
        total *= 2

    if hari.lower() == "jumat":
        print("🎉 Diskon Jumat Berkah 10%!")
        total *= 0.9
    elif hari.lower() == "kamis":
        print("🎉 Diskon Kamis Hemat 5%!")
        total *= 0.95

    return int(total)


# ==================================
# FUNGSI TAMPILKAN LIST HARGA
# ==================================
def tampilkan_list_harga(destinasi):
    tarif = {"Mobil": 2000, "Elf": 2500, "Bus": 3000}

    print("\n=== ESTIMASI HARGA PERJALANAN ===")
    print("Tujuan   | Kendaraan | Sekali Jalan | Pulang Pergi")
    print("---------------------------------------------------")

    for d in destinasi.values():
        for k, t in tarif.items():
            sekali = d["jarak"] * t
            print(f"{d['nama']:<8} | {k:<9} | Rp{sekali:,}     | Rp{sekali*2:,}")
        print("---------------------------------------------------")


# ==================================
# FUNGSI PEMBAYARAN
# ==================================
def payment(total):
    print("\n=== METODE PEMBAYARAN ===")
    print("1. DANA (Gratis Admin)")
    print("2. BCA (Admin Rp2.500)")
    print("3. BRI (Admin Rp2.000)")

    metode = input("Pilih metode (1/2/3): ")

    admin = 0
    nama = ""

    if metode == "1":
        nama = "DANA"
    elif metode == "2":
        nama = "BCA"
        admin = 2500
    elif metode == "3":
        nama = "BRI"
        admin = 2000
    else:
        print("❌ Input salah!")
        return None

    total_bayar = total + admin

    print("\n=== BUKTI PEMBAYARAN ===")
    print(f"Tanggal      : {datetime.now().strftime('%d-%m-%Y %H:%M')}")
    print(f"Metode Bayar : {nama}")
    print(f"Biaya Admin  : Rp{admin:,}")
    print(f"Total Bayar  : Rp{total_bayar:,}")
    print("✅ Pembayaran Berhasil")

    return total_bayar


# ==================================
# PROGRAM UTAMA
# ==================================
def main():

    destinasi = {
        "1": {"nama": "Jakarta", "jarak": 120},
        "2": {"nama": "Bandung", "jarak": 95},
        "3": {"nama": "Bogor", "jarak": 60}
    }

    booking_list = []

    print("====================================")
    print(" SELAMAT DATANG DI TRAVEL HAJI BAROKAH ")
    print("====================================")

    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Booking Tiket")
        print("2. Lihat / Batalkan Booking")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ")

        # ===============================
        # MENU 1 : BOOKING
        # ===============================
        if pilihan == "1":
            tampilkan_list_harga(destinasi)

            print("\n--- DAFTAR DESTINASI ---")
            print("No | Tujuan   | Jarak")
            print("-----------------------")
            for k, v in destinasi.items():
                print(f"{k}  | {v['nama']:<8} | {v['jarak']} KM")

            tujuan_id = input("\nPilih nomor tujuan: ")
            if tujuan_id not in destinasi:
                print("❌ Input salah!")
                continue

            print("\n--- JENIS KENDARAAN ---")
            print("1. Mobil")
            print("2. Elf")
            print("3. Bus")

            pilih = input("Pilih kendaraan (1/2/3): ")

            kendaraan = {"1": "Mobil", "2": "Elf", "3": "Bus"}.get(pilih)
            if not kendaraan:
                print("❌ Input salah!")
                continue

            hari = input("Masukkan hari keberangkatan: ")
            jam = input("Masukkan jam (contoh 08:00): ")
            pp = input("Pulang Pergi? (y/n): ").lower() == "y"

            biaya = hitung_biaya(destinasi[tujuan_id]["jarak"], kendaraan, pp, hari)
            total = payment(biaya)
            if total is None:
                continue

            booking_list.append({
                "tujuan": destinasi[tujuan_id]["nama"],
                "kendaraan": kendaraan,
                "hari": hari,
                "jam": jam,
                "pp": "Ya" if pp else "Tidak",
                "total": total
            })

            print("✅ Booking berhasil disimpan!")

        # ===============================
        # MENU 2 : LIHAT / HAPUS
        # ===============================
        elif pilihan == "2":

            while True:
                print("\n--- DAFTAR BOOKING ---")
                print("No | Tujuan | Kendaraan | Hari | Jam | PP | Total")
                print("--------------------------------------------------")

                if not booking_list:
                    print("   (Belum ada pesanan)")
                    print("--------------------------------------------------")
                    break

                for i, b in enumerate(booking_list):
                    print(f"{i+1}  | {b['tujuan']:<7} | {b['kendaraan']:<9} | "
                          f"{b['hari']:<6} | {b['jam']} | {b['pp']} | Rp{b['total']:,}")

                hapus = input("\nBatalkan booking? (nomor / Enter untuk kembali): ")

                if hapus == "":
                    break

                if hapus.isdigit():
                    idx = int(hapus) - 1
                    if 0 <= idx < len(booking_list):
                        booking_list.pop(idx)
                        print("❌ Booking dibatalkan.")
                    else:
                        print("❌ Nomor tidak valid!")
                else:
                    print("❌ Input salah!")

        # ===============================
        # MENU 3 : KELUAR
        # ===============================
        elif pilihan == "3":
            print("🙏 Terima kasih telah menggunakan Travel Haji Barokah!")
            break

        else:
            print("❌ Input salah!")


if __name__ == "__main__":
    main()