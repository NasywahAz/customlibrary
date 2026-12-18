from library.function import (
    normalize_text, transform_data, filter_data, aggregate_data,
    calculate_average, sort_data, search_data, flatten_data,
    create_discount, validate_data
)

produk = [
    {"nama": "Laptop", "kategori": "Elektronik", "harga": 12000000, "stok": 5},
    {"nama": "Mouse", "kategori": "Aksesoris", "harga": 150000, "stok": 20},
    {"nama": "Keyboard", "kategori": "Aksesoris", "harga": 350000, "stok": 0},
    {"nama": "Monitor", "kategori": "Elektronik", "harga": 2500000, "stok": 8},
]

@validate_data
def katalog_tersedia(data):
    return filter_data(data, lambda item: item["stok"] > 0)


def tampilkan_produk(data):
    if not data:
        print("Produk tidak ditemukan.")
        return

    print("\n=== DAFTAR PRODUK ===")
    for item in data:
        print(f"Nama     : {item['nama']}")
        print(f"Kategori : {item['kategori']}")
        print(f"Harga    : Rp{item['harga']:,}")
        print(f"Stok     : {item['stok']}")
        print("-" * 30)


while True:
    print("\n========== TOKO ONLINE ==========")
    print("1. Lihat semua produk")
    print("2. Cari produk")
    print("3. Tampilkan produk tersedia")
    print("4. Urutkan produk berdasarkan harga")
    print("5. Hitung diskon produk")
    print("6. Hitung total stok")
    print("7. Hitung rata-rata harga")
    print("8. Normalisasi nama produk")
    print("9. Lihat data varian")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan: ")

    if pilihan == "1":
        tampilkan_produk(produk)

    elif pilihan == "2":
        keyword = input("Masukkan nama produk yang dicari: ")
        hasil = search_data(produk, keyword, "nama")
        tampilkan_produk(hasil)

    elif pilihan == "3":
        hasil = katalog_tersedia(produk)
        tampilkan_produk(hasil)

    elif pilihan == "4":
        hasil = sort_data(produk, lambda item: item["harga"])
        tampilkan_produk(hasil)

    elif pilihan == "5":
        nama = input("Masukkan nama produk: ")
        item = next(
            (p for p in produk if p["nama"].lower() == nama.lower()),
            None
        )

        if item:
            diskon = float(input("Masukkan diskon (%): "))
            if 0 <= diskon <= 100:
                harga_baru = create_discount(diskon)(item["harga"])
                print(f"Harga awal : Rp{item['harga']:,}")
                print(f"Harga diskon: Rp{harga_baru:,.0f}")
            else:
                print("Diskon harus antara 0 sampai 100.")
        else:
            print("Produk tidak ditemukan.")

    elif pilihan == "6":
        total = aggregate_data(
            produk,
            lambda total, item: total + item["stok"],
            0
        )
        print(f"Total seluruh stok: {total}")

    elif pilihan == "7":
        rata_rata = calculate_average(
            [item["harga"] for item in produk]
        )
        print(f"Rata-rata harga: Rp{rata_rata:,.0f}")

    elif pilihan == "8":
        hasil = transform_data(
            produk,
            lambda item: normalize_text(item["nama"])
        )
        print("Nama produk normal:", hasil)

    elif pilihan == "9":
        varian = flatten_data(
            [["reguler", ["premium"]], ["hemat"]]
        )
        print("Data varian:", varian)

    elif pilihan == "0":
        print("Terima kasih telah menggunakan Toko Online!")
        break

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
