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

barang = [
    {"nama": "Kertas A4", "lokasi": "Gudang A", "stok": 12, "harga": 55000},
    {"nama": "Tinta Printer", "lokasi": "Gudang B", "stok": 3, "harga": 85000},
    {"nama": "Pulpen", "lokasi": "Gudang A", "stok": 50, "harga": 3000},
]


@validate_data
def stok_menipis(data):
    return filter_data(
        data,
        lambda item: item["stok"] < 10
    )


def tampilkan_barang(data):
    if not data:
        print("Barang tidak ditemukan.")
        return

    print("\n=== DAFTAR BARANG ===")
    for item in data:
        print(f"Nama   : {item['nama']}")
        print(f"Lokasi : {item['lokasi']}")
        print(f"Stok   : {item['stok']}")
        print(f"Harga  : Rp{item['harga']:,}")
        print("-" * 30)


while True:
    print("\n========== SISTEM INVENTARIS ==========")
    print("1. Lihat semua barang")
    print("2. Cari barang")
    print("3. Cek stok menipis")
    print("4. Urutkan barang berdasarkan stok")
    print("5. Hitung total unit barang")
    print("6. Hitung rata-rata harga")
    print("7. Normalisasi nama barang")
    print("8. Hitung diskon supplier")
    print("9. Lihat lokasi penyimpanan")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan: ")

    if pilihan == "1":
        tampilkan_barang(barang)

    elif pilihan == "2":
        keyword = input("Masukkan nama barang yang dicari: ")
        hasil = search_data(barang, keyword, "nama")
        tampilkan_barang(hasil)

    elif pilihan == "3":
        hasil = stok_menipis(barang)
        tampilkan_barang(hasil)

    elif pilihan == "4":
        hasil = sort_data(
            barang,
            lambda item: item["stok"]
        )
        tampilkan_barang(hasil)

    elif pilihan == "5":
        total = aggregate_data(
            barang,
            lambda total, item: total + item["stok"],
            0
        )
        print(f"Total seluruh unit barang: {total}")

    elif pilihan == "6":
        rata = calculate_average(
            [item["harga"] for item in barang]
        )
        print(f"Rata-rata harga barang: Rp{rata:,.0f}")

    elif pilihan == "7":
        hasil = transform_data(
            barang,
            lambda item: normalize_text(item["nama"])
        )
        print("Nama barang setelah normalisasi:", hasil)

    elif pilihan == "8":
        nama = input("Masukkan nama barang: ")

        item = next(
            (b for b in barang if b["nama"].lower() == nama.lower()),
            None
        )

        if item:
            try:
                diskon = float(input("Masukkan diskon supplier (%): "))

                if 0 <= diskon <= 100:
                    harga_baru = create_discount(diskon)(item["harga"])
                    print(f"Harga awal: Rp{item['harga']:,}")
                    print(f"Harga setelah diskon: Rp{harga_baru:,.0f}")
                else:
                    print("Diskon harus antara 0 sampai 100.")

            except ValueError:
                print("Input diskon harus berupa angka.")
        else:
            print("Barang tidak ditemukan.")

    elif pilihan == "9":
        lokasi = flatten_data(
            [["Gudang A", ["Rak 1", "Rak 2"]], ["Gudang B"]]
        )
        print("Lokasi penyimpanan:", lokasi)

    elif pilihan == "0":
        print("Terima kasih telah menggunakan Sistem Inventaris!")
        break

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
