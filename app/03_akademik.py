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

mahasiswa = [
    {"nama": "Alya Putri", "kelas": "A", "nilai": [85, 90, 88]},
    {"nama": "Bima Saputra", "kelas": "B", "nilai": [70, 75, 72]},
    {"nama": "Citra Dewi", "kelas": "A", "nilai": [95, 92, 98]},
]


@validate_data
def mahasiswa_lulus(data):
    return filter_data(
        data,
        lambda item: calculate_average(item["nilai"]) >= 75
    )


def tampilkan_mahasiswa(data):
    if not data:
        print("Data mahasiswa tidak ditemukan.")
        return

    print("\n=== DATA MAHASISWA ===")
    for item in data:
        rata = calculate_average(item["nilai"])

        print(f"Nama       : {item['nama']}")
        print(f"Kelas      : {item['kelas']}")
        print(f"Nilai      : {item['nilai']}")
        print(f"Rata-rata  : {rata:.2f}")
        print("-" * 30)


while True:
    print("\n========== SISTEM AKADEMIK ==========")
    print("1. Lihat semua mahasiswa")
    print("2. Cari mahasiswa")
    print("3. Tampilkan mahasiswa lulus")
    print("4. Urutkan peringkat mahasiswa")
    print("5. Hitung rata-rata seluruh nilai")
    print("6. Hitung jumlah seluruh nilai")
    print("7. Normalisasi nama mahasiswa")
    print("8. Simulasi konfigurasi nilai")
    print("9. Lihat seluruh nilai mahasiswa")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan: ")

    if pilihan == "1":
        tampilkan_mahasiswa(mahasiswa)

    elif pilihan == "2":
        keyword = input("Masukkan nama mahasiswa: ")
        hasil = search_data(mahasiswa, keyword, "nama")
        tampilkan_mahasiswa(hasil)

    elif pilihan == "3":
        hasil = mahasiswa_lulus(mahasiswa)
        tampilkan_mahasiswa(hasil)

    elif pilihan == "4":
        hasil = sort_data(
            mahasiswa,
            lambda item: calculate_average(item["nilai"]),
            reverse=True
        )
        tampilkan_mahasiswa(hasil)

    elif pilihan == "5":
        semua_nilai = flatten_data(
            [item["nilai"] for item in mahasiswa]
        )
        rata = calculate_average(semua_nilai)
        print(f"Rata-rata seluruh nilai: {rata:.2f}")

    elif pilihan == "6":
        semua_nilai = flatten_data(
            [item["nilai"] for item in mahasiswa]
        )
        jumlah = aggregate_data(
            semua_nilai,
            lambda total, nilai: total + nilai,
            0
        )
        print(f"Jumlah seluruh nilai: {jumlah}")

    elif pilihan == "7":
        hasil = transform_data(
            mahasiswa,
            lambda item: normalize_text(item["nama"])
        )
        print("Nama mahasiswa setelah normalisasi:", hasil)

    elif pilihan == "8":
        nilai = float(input("Masukkan nilai awal: "))
        diskon = float(input("Masukkan konfigurasi persentase (%): "))

        if 0 <= diskon <= 100:
            hasil = create_discount(diskon)(nilai)
            print(f"Nilai awal: {nilai}")
            print(f"Hasil setelah konfigurasi: {hasil:.2f}")
        else:
            print("Persentase harus antara 0 sampai 100.")

    elif pilihan == "9":
        semua_nilai = flatten_data(
            [item["nilai"] for item in mahasiswa]
        )
        print("Seluruh nilai mahasiswa:", semua_nilai)

    elif pilihan == "0":
        print("Terima kasih telah menggunakan Sistem Akademik!")
        break

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
