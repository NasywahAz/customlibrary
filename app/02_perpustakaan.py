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

buku = [
    {"judul": "Python Dasar", "penulis": "Andi", "tahun": 2022, "tersedia": True},
    {"judul": "Pemrograman Fungsional", "penulis": "Budi", "tahun": 2024, "tersedia": True},
    {"judul": "Struktur Data", "penulis": "Citra", "tahun": 2021, "tersedia": False},
]


@validate_data
def buku_tersedia(data):
    return filter_data(data, lambda item: item["tersedia"])


def tampilkan_buku(data):
    if not data:
        print("Buku tidak ditemukan.")
        return

    print("\n=== DAFTAR BUKU ===")
    for item in data:
        status = "Tersedia" if item["tersedia"] else "Dipinjam"

        print(f"Judul   : {item['judul']}")
        print(f"Penulis : {item['penulis']}")
        print(f"Tahun   : {item['tahun']}")
        print(f"Status  : {status}")
        print("-" * 30)


while True:
    print("\n========== PERPUSTAKAAN ==========")
    print("1. Lihat semua buku")
    print("2. Cari buku")
    print("3. Tampilkan buku tersedia")
    print("4. Urutkan buku berdasarkan tahun")
    print("5. Hitung jumlah buku")
    print("6. Hitung rata-rata tahun terbit")
    print("7. Normalisasi judul buku")
    print("8. Simulasi diskon tarif")
    print("9. Lihat kategori buku")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan: ")

    if pilihan == "1":
        tampilkan_buku(buku)

    elif pilihan == "2":
        keyword = input("Masukkan judul buku yang dicari: ")
        hasil = search_data(buku, keyword, "judul")
        tampilkan_buku(hasil)

    elif pilihan == "3":
        hasil = buku_tersedia(buku)
        tampilkan_buku(hasil)

    elif pilihan == "4":
        hasil = sort_data(
            buku,
            lambda item: item["tahun"],
            reverse=True
        )
        tampilkan_buku(hasil)

    elif pilihan == "5":
        jumlah = aggregate_data(
            buku,
            lambda total, item: total + 1,
            0
        )
        print(f"Jumlah seluruh buku: {jumlah}")

    elif pilihan == "6":
        rata = calculate_average(
            [item["tahun"] for item in buku]
        )
        print(f"Rata-rata tahun terbit: {rata:.2f}")

    elif pilihan == "7":
        hasil = transform_data(
            buku,
            lambda item: normalize_text(item["judul"])
        )
        print("Judul buku setelah normalisasi:", hasil)

    elif pilihan == "8":
        tarif = 5000
        diskon = float(input("Masukkan persentase diskon (%): "))

        if 0 <= diskon <= 100:
            hasil = create_discount(diskon)(tarif)
            print(f"Tarif awal : Rp{tarif:,}")
            print(f"Tarif setelah diskon: Rp{hasil:,.0f}")
        else:
            print("Diskon harus antara 0 sampai 100.")

    elif pilihan == "9":
        kategori = flatten_data(
            [["teknologi", ["pemrograman"]], ["referensi"]]
        )
        print("Kategori buku:", kategori)

    elif pilihan == "0":
        print("Terima kasih telah menggunakan Perpustakaan!")
        break

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
