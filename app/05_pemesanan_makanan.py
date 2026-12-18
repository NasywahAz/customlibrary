from library.function import (
    aggregate_data,
    calculate_average,
    create_discount,
    filter_data,
    flatten_data,
    normalize_text,
    search_data,
    sort_data,
    transform_data,
    validate_data,
)

menu = [
    {"nama": "Nasi Goreng", "kategori": "Makanan", "harga": 18000, "tersedia": True},
    {"nama": "Mie Ayam", "kategori": "Makanan", "harga": 16000, "tersedia": True},
    {"nama": "Es Teh", "kategori": "Minuman", "harga": 5000, "tersedia": False},
    {"nama": "Jus Jeruk", "kategori": "Minuman", "harga": 10000, "tersedia": True},
]

pesanan = []


@validate_data
def menu_tersedia(data):
    return filter_data(
        data,
        lambda item: item["tersedia"]
    )


def tampilkan_menu(data):
    if not data:
        print("Menu tidak ditemukan.")
        return

    print("\n=== DAFTAR MENU ===")
    for item in data:
        status = "Tersedia" if item["tersedia"] else "Habis"

        print(f"Nama     : {item['nama']}")
        print(f"Kategori : {item['kategori']}")
        print(f"Harga    : Rp{item['harga']:,}")
        print(f"Status   : {status}")
        print("-" * 30)


while True:
    print("\n========== PEMESANAN MAKANAN ==========")
    print("1. Lihat semua menu")
    print("2. Cari menu")
    print("3. Lihat menu tersedia")
    print("4. Urutkan menu berdasarkan harga")
    print("5. Tambahkan pesanan")
    print("6. Lihat total pembayaran")
    print("7. Hitung diskon member")
    print("8. Hitung rata-rata harga menu")
    print("9. Normalisasi nama menu")
    print("10. Lihat opsi menu")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan: ")

    if pilihan == "1":
        tampilkan_menu(menu)

    elif pilihan == "2":
        keyword = input("Masukkan nama menu yang dicari: ")
        hasil = search_data(menu, keyword, "nama")
        tampilkan_menu(hasil)

    elif pilihan == "3":
        hasil = menu_tersedia(menu)
        tampilkan_menu(hasil)

    elif pilihan == "4":
        hasil = sort_data(
            menu,
            lambda item: item["harga"]
        )
        tampilkan_menu(hasil)

    elif pilihan == "5":
        tampilkan_menu(menu_tersedia(menu))
        nama = input("Masukkan nama menu yang ingin dipesan: ")

        item = next(
            (m for m in menu if m["nama"].lower() == nama.lower()),
            None
        )

        if item and item["tersedia"]:
            try:
                jumlah = int(input("Masukkan jumlah pesanan: "))

                if jumlah > 0:
                    pesanan.append({
                        "menu": item["nama"],
                        "jumlah": jumlah,
                        "harga": item["harga"]
                    })
                    print(f"{jumlah} {item['nama']} berhasil ditambahkan.")
                else:
                    print("Jumlah pesanan harus lebih dari 0.")

            except ValueError:
                print("Jumlah harus berupa angka.")

        elif item:
            print("Maaf, menu tersebut sedang habis.")
        else:
            print("Menu tidak ditemukan.")

    elif pilihan == "6":
        if not pesanan:
            print("Belum ada pesanan.")
        else:
            print("\n=== RINCIAN PESANAN ===")

            for item in pesanan:
                subtotal = item["jumlah"] * item["harga"]
                print(
                    f"{item['menu']} x{item['jumlah']} "
                    f"= Rp{subtotal:,}"
                )

            total = aggregate_data(
                pesanan,
                lambda total, item: total + (
                    item["jumlah"] * item["harga"]
                ),
                0
            )

            print(f"Total pembayaran: Rp{total:,}")

    elif pilihan == "7":
        if not pesanan:
            print("Belum ada pesanan.")
        else:
            total = aggregate_data(
                pesanan,
                lambda total, item: total + (
                    item["jumlah"] * item["harga"]
                ),
                0
            )

            try:
                diskon = float(
                    input("Masukkan diskon member (%): ")
                )

                if 0 <= diskon <= 100:
                    total_diskon = create_discount(diskon)(total)
                    print(f"Total awal: Rp{total:,}")
                    print(f"Total setelah diskon: Rp{total_diskon:,.0f}")
                else:
                    print("Diskon harus antara 0 sampai 100.")

            except ValueError:
                print("Diskon harus berupa angka.")

    elif pilihan == "8":
        rata = calculate_average(
            [item["harga"] for item in menu]
        )
        print(f"Rata-rata harga menu: Rp{rata:,.0f}")

    elif pilihan == "9":
        hasil = transform_data(
            menu,
            lambda item: normalize_text(item["nama"])
        )
        print("Nama menu setelah normalisasi:", hasil)

    elif pilihan == "10":
        opsi = flatten_data(
            [["makanan", ["pedas", "tidak pedas"]], ["minuman"]]
        )
        print("Opsi menu:", opsi)

    elif pilihan == "0":
        print("Terima kasih telah menggunakan Sistem Pemesanan Makanan!")
        break

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
