data_siswa = []

def tambah_siswa():
    nama = input("Masukkan nama siswa: ")
    kelas = input("Masukkan kelas siswa: ")
    nilai = int(input("Masukkan nilai siswa: "))
    siswa = {"nama": nama, "kelas": kelas, "nilai": nilai}
    data_siswa.append(siswa)
    print("Data berhasil ditambahkan!\n")

def tampilkan_siswa():
    if len(data_siswa) == 0:
        print("Data masih kosong.\n")
    else:
        print("Daftar Siswa:")
        for i, siswa in enumerate(data_siswa, start=1):
            print(f"{i}. Nama: {siswa['nama']}, Kelas: {siswa['kelas']}, Nilai: {siswa['nilai']}")
        print()

def urutkan_siswa():
    data_siswa.sort(key=lambda x: x["nilai"], reverse=True)
    print("Data berhasil diurutkan berdasarkan nilai (tertinggi ke terendah).\n")

def cari_siswa():
    nama = input("Masukkan nama siswa yang dicari: ")
    for siswa in data_siswa:
        if siswa["nama"].lower() == nama.lower():
            print(f"Data ditemukan: Nama: {siswa['nama']}, Kelas: {siswa['kelas']}, Nilai: {siswa['nilai']}\n")
            return
    print("Data tidak ditemukan.\n")

def edit_siswa():
    nama = input("Masukkan nama siswa yang ingin diedit: ")
    for siswa in data_siswa:
        if siswa["nama"].lower() == nama.lower():
            siswa["kelas"] = input("Masukkan kelas baru: ")
            siswa["nilai"] = int(input("Masukkan nilai baru: "))
            print("Data berhasil diperbarui.\n")
            return
    print("Data tidak ditemukan.\n")


def hapus_siswa():
    nama = input("Masukkan nama siswa yang ingin dihapus: ")
    for siswa in data_siswa:
        if siswa["nama"].lower() == nama.lower():
            data_siswa.remove(siswa)
            print("Data berhasil dihapus.\n")
            return
    print("Data tidak ditemukan.\n")

# Program utama
while True:
    print("=== MENU MANAJEMEN SISWA ===")
    print("1. Tambah Data Siswa")
    print("2. Tampilkan Data Siswa")
    print("3. Urutkan Data Siswa")
    print("4. Cari Data Siswa")
    print("5. Edit Data Siswa")
    print("6. Hapus Data Siswa")
    print("7. Keluar")

    pilihan = input("Pilih menu (1-7): ")

    if pilihan == "1":
        tambah_siswa()
    elif pilihan == "2":
        tampilkan_siswa()
    elif pilihan == "3":
        urutkan_siswa()
    elif pilihan == "4":
        cari_siswa()
    elif pilihan == "5":
        edit_siswa()
    elif pilihan == "6":
        hapus_siswa()
    elif pilihan == "7":
        print("Program selesai. Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!\n")
