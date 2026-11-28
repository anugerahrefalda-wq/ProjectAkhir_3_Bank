# ==========================================
# SISTEM LAYANAN TRANSAKSI BANK SEDERHANA
# ==========================================
import time
import json
print("===== PENDAFTARAN PENGGUNA =====")

username = input("Buat username: ")
password = input("Buat password: ")

print("\nPendaftaran berhasil!")
print("\n===== LOGIN PENGGUNA =====")

kesempatan = 3

while kesempatan > 0:
    username_login = input("Masukkan username: ")
    password_login = input("Masukkan password: ")

    if username_login == username and password_login == password:
        print("\nLogin berhasil! Selamat datang di layanan bank.")
        break
    else:
        kesempatan -= 1
        print("Username atau password salah!")
        print("Sisa kesempatan:", kesempatan)

if kesempatan == 0:
    print("Akses ditolak. Silakan coba kembali.")
# Membuat PIN
while True:
    pin = input("Masukkan PIN baru (4 angka): ")

    if len(pin) == 4 and pin.isdigit():
        break
    else:
        print("PIN harus terdiri dari 4 angka!")

# Data rekening
saldo = 1000000
riwayat = []
batas_waktu = 60
waktu_aktivitas = time.time()

# 1. DATA SELURUH NASABAH
data_nasabah = {}
nomor_rekening = "1234567890"
rekening_tambahan = []

# Fungsi menyimpan data
def simpan_data():
    try:
        with open("data_nasabah.json", "w") as file:
            json.dump(data_nasabah, file, indent=4)
        print("Data berhasil disimpan!")
    except OSError:
        print("Data gagal disimpan!")

# Fungsi memuat data
def muat_data():
    try:
        with open("data_nasabah.json", "r") as file:
            data_tersimpan = json.load(file)

        data_nasabah.clear()
        data_nasabah.update(data_tersimpan)

    except FileNotFoundError:
        print("Belum ada data tersimpan. Membuat data nasabah baru.")

    except json.JSONDecodeError:
        print("File JSON kosong atau formatnya tidak valid.")

# Memuat data sebelum pendaftaran profil
muat_data()

# Memeriksa apakah rekening utama sudah ada
if nomor_rekening in data_nasabah:
    data = data_nasabah[nomor_rekening]

    nama_nasabah = data["nama"]
    nik = data["nik"]
    umur = data["umur"]
    alamat = data["alamat"]
    telepon = data["telepon"]
    saldo = data["saldo"]
    riwayat = data.get("riwayat", [])

    print("Data nasabah berhasil dimuat!")

else:
    print("\n===== PENDAFTARAN PROFIL NASABAH =====")

    nama_nasabah = input("Masukkan nama lengkap: ")
    alamat = input("Masukkan alamat: ")
    telepon = input("Masukkan nomor telepon: ")

    while True:
        nik = input("Masukkan NIK KTP (16 digit): ")

        if not nik.isdigit() or len(nik) != 16:
            print("NIK harus tepat 16 angka.")
        else:
            break

    while True:
        try:
            umur = int(input("Masukkan umur: "))

            if umur < 17:
                print("Umur minimal 17 tahun.")
            else:
                break

        except ValueError:
            print("Umur harus berupa angka!")

    data_nasabah[nomor_rekening] = {
        "nama": nama_nasabah,
        "nik": nik,
        "umur": umur,
        "alamat": alamat,
        "telepon": telepon,
        "saldo": saldo,
        "status": "Aktif",
        "riwayat": riwayat.copy()
    }

    simpan_data()

# ===== PROGRAM KONFIRMASI TRANSAKSI =====
def konfirmasi_transaksi(jenis, nominal, tujuan=""):
    print("\n===== KONFIRMASI TRANSAKSI =====")
    print("Jenis transaksi :", jenis)
    print("Nominal       : Rp", format(nominal, ",").replace(",", "."))

    if tujuan != "":
        print("Nomor rekening tujuan:", tujuan)

    konfirmasi = input("Apakah transaksi ingin dilanjutkan? (y/n): ")

    if konfirmasi.lower() == "y":
        print("Transaksi dikonfirmasi.")
        return True
    else:
        print("Transaksi dibatalkan.")
        return False

# Program notifikasi
def notifikasi(jenis, nominal, saldo):
    print("\n===== NOTIFIKASI TRANSAKSI =====")
    print("Transaksi      :", jenis)
    print("Nominal       : Rp", format(nominal, ",").replace(",", "."))
    print("Saldo sekarang : Rp", format(saldo, ",").replace(",", "."))
    print("Status        : Transaksi berhasil")

    # FUNGSI PEMBAYARAN
def menu_pembayaran():
    global saldo

    while True:
        print("\n===== MENU PEMBAYARAN =====")
        print("1. Pembayaran Listrik")
        print("2. Pembayaran Air (PDAM)")
        print("3. Pembelian Pulsa")
        print("4. Pembelian Paket Data")
        print("5. Pembayaran Internet")
        print("6. Pembayaran BPJS")
        print("7. Pembayaran Pendidikan")
        print("8. Pembayaran E-Commerce")
        print("9. Pembayaran Pajak")
        print("10. Kembali")

        pilihan_bayar = input("Pilih pembayaran: ")

        if pilihan_bayar == "10":
            break

        elif pilihan_bayar == "1":
            jenis = "Pembayaran Listrik"
        elif pilihan_bayar == "2":
            jenis = "Pembayaran Air (PDAM)"
        elif pilihan_bayar == "3":
            jenis = "Pembelian Pulsa"
        elif pilihan_bayar == "4":
            jenis = "Pembelian Paket Data"
        elif pilihan_bayar == "5":
            jenis = "Pembayaran Internet"
        elif pilihan_bayar == "6":
            jenis = "Pembayaran BPJS"
        elif pilihan_bayar == "7":
            jenis = "Pembayaran Pendidikan"
        elif pilihan_bayar == "8":
            jenis = "Pembayaran E-Commerce"
        elif pilihan_bayar == "9":
            jenis = "Pembayaran Pajak"
        else:
            print("Pilihan tidak tersedia.")
            continue

        nomor_pelanggan = input("Masukkan nomor pelanggan: ")

        try:
            nominal = int(input("Masukkan nominal pembayaran: Rp"))

            if nominal <= 0:
                print("Nominal harus lebih dari 0.")

            elif nominal > saldo:
                print("Saldo tidak mencukupi.")

            else:
                if konfirmasi_transaksi(jenis, nominal, nomor_pelanggan):
                    saldo -= nominal
                    riwayat.append(jenis + " Rp" + str(nominal))
                    print("Pembayaran berhasil!")
                    notifikasi(jenis, nominal, saldo)
                    data_nasabah[nomor_rekening]["saldo"] = saldo
                    data_nasabah[nomor_rekening]["riwayat"] = riwayat.copy()

                    simpan_data()
                else:
                    print("Pembayaran dibatalkan.")

        except ValueError:
            print("Nominal harus berupa angka!")


def informasi_profil():
    print("\n===== INFORMASI PROFIL =====")
    print("Nama           :", nama_nasabah)
    print("Alamat         :", alamat)
    print("Nomor Telepon :", telepon)
def edit_profil():
    global nama_nasabah, alamat, telepon

    print("\n===== EDIT PROFIL =====")
    print("1. Ubah Nama")
    print("2. Ubah Alamat")
    print("3. Ubah Nomor Telepon")
    print("4. Kembali")

    edit = input("Pilih data yang ingin diubah: ")

    if edit == "1":
        nama_nasabah = input("Masukkan nama baru: ")
        data_nasabah[nomor_rekening]["nama"] = nama_nasabah

    elif edit == "2":
        alamat = input("Masukkan alamat baru: ")
        data_nasabah[nomor_rekening]["alamat"] = alamat

    elif edit == "3":
        telepon = input("Masukkan nomor telepon baru: ")
        data_nasabah[nomor_rekening]["telepon"] = telepon

    elif edit == "4":
        return

    else:
        print("Pilihan tidak tersedia.")
        return

    simpan_data()
    print("Profil berhasil diperbarui!")

def informasi_rekening():
    print("\n===== INFORMASI NOMOR REKENING =====")
    print("Nomor rekening utama:", nomor_rekening)

    if len(rekening_tambahan) > 0:
        print("Rekening tambahan:")
        for rekening in rekening_tambahan:
            print(rekening)
    else:
        print("Belum memiliki rekening tambahan.")

def buka_rekening():
    rekening_baru = input("Masukkan nomor rekening baru (10 digit): ")

    if rekening_baru.isdigit() and len(rekening_baru) == 10:
        if rekening_baru == nomor_rekening or rekening_baru in rekening_tambahan:
            print("Nomor rekening sudah digunakan.")
        else:
            rekening_tambahan.append(rekening_baru)
            print("Rekening baru berhasil ditambahkan!")
    else:
        print("Nomor rekening harus terdiri dari 10 digit angka.")
def tutup_rekening():
    print("\n===== TUTUP REKENING =====")

    if len(rekening_tambahan) == 0:
        print("Tidak ada rekening tambahan yang dapat ditutup.")
        return

    for rekening in rekening_tambahan:
        print(rekening)

    rekening_tutup = input("Masukkan nomor rekening yang ingin ditutup: ")

    if rekening_tutup in rekening_tambahan:
        konfirmasi = input("Yakin ingin menutup rekening? (y/n): ")

        if konfirmasi.lower() == "y":
            rekening_tambahan.remove(rekening_tutup)
            print("Rekening berhasil ditutup.")
        else:
            print("Penutupan rekening dibatalkan.")
    else:
        print("Nomor rekening tidak ditemukan.")
def cetak_buku_tabungan():
    print("\n===== BUKU TABUNGAN =====")
    print("Nama nasabah :", nama_nasabah)
    print("No rekening  :", nomor_rekening)
    print("Saldo akhir  : Rp", format(saldo, ",").replace(",", "."))

    print("\n===== CATATAN TRANSAKSI =====")

    if len(riwayat) == 0:
        print("Belum ada transaksi.")
    else:
        for transaksi in riwayat:
            print(transaksi)

    print("============================")
def unduh_laporan():
    try:
        with open("laporan_transaksi.txt", "w") as file:
            file.write("===== LAPORAN TRANSAKSI BANK =====\n")
            file.write("Nama nasabah: " + nama_nasabah + "\n")
            file.write("Nomor rekening: " + nomor_rekening + "\n")
            file.write("Saldo akhir: Rp" + str(saldo) + "\n\n")

            file.write("===== RIWAYAT TRANSAKSI =====\n")

            if len(riwayat) == 0:
                file.write("Belum ada transaksi.\n")
            else:
                for transaksi in riwayat:
                    file.write(transaksi + "\n")

        print("Laporan berhasil dibuat!")
        print("Nama file: laporan_transaksi.txt")

    except Exception:
        print("Gagal membuat laporan.")  

def informasi_tabungan():
    print("\n===== INFORMASI JENIS TABUNGAN =====")
    print("1. Tabungan Reguler")
    print("   Tabungan untuk menyimpan uang dan")
    print("   melakukan transaksi sehari-hari.")

    print("\n2. Tabungan Pelajar")
    print("   Tabungan untuk kebutuhan pelajar")
    print("   dengan penyimpanan uang sederhana.")

    print("\n3. Tabungan Berjangka")
    print("   Tabungan untuk menyimpan uang")
    print("   dalam jangka waktu tertentu.")

    print("\n4. Tabungan Bisnis")
    print("   Tabungan untuk keperluan transaksi usaha.")

# ===== FUNGSI ADMIN PENGELOLA =====

def menu_admin():
    global nama_nasabah, alamat, telepon, saldo, riwayat, waktu_aktivitas

    print("\n===== LOGIN ADMIN =====")
    user_admin = input("Username admin: ")
    pass_admin = input("Password admin: ")

    if user_admin != "admin" or pass_admin != "admin123":
        print("Username atau password admin salah!")
        return

    # Memperbarui data nasabah yang sedang digunakan
    if nomor_rekening in data_nasabah:
        data_nasabah[nomor_rekening]["nama"] = nama_nasabah
        data_nasabah[nomor_rekening]["nik"] = nik
        data_nasabah[nomor_rekening]["umur"] = umur
        data_nasabah[nomor_rekening]["alamat"] = alamat
        data_nasabah[nomor_rekening]["telepon"] = telepon
        data_nasabah[nomor_rekening]["saldo"] = saldo
        data_nasabah[nomor_rekening]["riwayat"] = riwayat.copy()

        simpan_data()
        print("Data nasabah berhasil disimpan!")

    else:
        print("Nomor rekening tidak ditemukan!")

    while True:
        print("\n===== MENU ADMIN PENGELOLA =====")
        print("1. Dashboard Bank")
        print("2. Data Seluruh Nasabah")
        print("3. Tambah Nasabah")
        print("4. Cari Nasabah")
        print("5. Edit Data Nasabah")
        print("6. Hapus Nasabah")
        print("7. Kelola Status Rekening")
        print("8. Lihat Seluruh Transaksi")
        print("9. Laporan Keuangan Bank")
        print("10. Logout Admin")

        pilihan_admin = input("Pilih menu admin: ")

        # 1. Dashboard Bank
        if pilihan_admin == "1":
            total_saldo = sum(
                data["saldo"] for data in data_nasabah.values()
            )
            rekening_aktif = sum(
                1 for data in data_nasabah.values()
                if data["status"] == "Aktif"
            )

            print("\n===== DASHBOARD BANK =====")
            print("Jumlah nasabah :", len(data_nasabah))
            print("Rekening aktif :", rekening_aktif)
            print("Total saldo    : Rp", format(total_saldo, ",").replace(",", "."))

        # 2. Data Seluruh Nasabah
        elif pilihan_admin == "2":
            print("\n===== DATA SELURUH NASABAH =====")

            for rekening, data in data_nasabah.items():
                print("\nNomor rekening:", rekening)
                print("Nama          :", data["nama"])
                print("NIK KTP       :", data["nik"])
                print("Umur          :", data["umur"])
                print("Alamat        :", data["alamat"])
                print("Telepon       :", data["telepon"])
                print("Saldo         : Rp", data["saldo"])
                print("Status        :", data["status"])
        
        # 3. Tambah Nasabah
        elif pilihan_admin == "3":
            print("\n===== TAMBAH NASABAH =====")

            rekening_baru = input("Nomor rekening (10 digit): ")

            if not rekening_baru.isdigit() or len(rekening_baru) != 10:
                print("Pendaftaran gagal! Nomor rekening harus 10 digit angka!")

            elif rekening_baru in data_nasabah:
                print("Nomor rekening sudah terdaftar!")

            else:
                nama = input("Nama nasabah: ")

                # Validasi NIK
                nik_baru = input("Masukkan NIK KTP (16 digit): ")

                if not nik_baru.isdigit() or len(nik_baru) != 16:
                    print("Pendaftaran gagal! NIK harus tepat 16 angka.")
                    continue

                # Memeriksa NIK yang sudah terdaftar
                nik_terdaftar = False

                for data in data_nasabah.values():
                    if data["nik"] == nik_baru:
                        nik_terdaftar = True
                        break

                if nik_terdaftar:
                    print("Pendaftaran gagal! NIK sudah terdaftar.")
                    continue

                # Validasi umur
                try:
                    umur_baru = int(input("Masukkan umur: "))

                    if umur_baru < 17:
                        print("Pendaftaran gagal! Umur minimal 17 tahun.")
                        continue

                except ValueError:
                    print("Umur harus berupa angka!")
                    continue

                alamat_baru = input("Alamat: ")
                telepon_baru = input("Nomor telepon: ")

                data_nasabah[rekening_baru] = {
                    "nama": nama,
                    "nik": nik_baru,
                    "umur": umur_baru,
                    "alamat": alamat_baru,
                    "telepon": telepon_baru,
                    "saldo": 0,
                    "status": "Aktif",
                    "riwayat": []
                }

                print("Nasabah berhasil ditambahkan!")
                simpan_data()

                simpan_data()
        # 4. Cari Nasabah
        elif pilihan_admin == "4":
            cari = input("Masukkan nama atau nomor rekening: ")
            ditemukan = False

            for rekening, data in data_nasabah.items():
                if cari.lower() == data["nama"].lower() or cari == rekening:
                    print("\nData nasabah ditemukan!")
                    print("Nama          :", data["nama"])
                    print("Nomor rekening:", rekening)
                    print("Alamat        :", data["alamat"])
                    print("Telepon       :", data["telepon"])
                    print("Saldo         : Rp", data["saldo"])
                    print("Status        :", data["status"])
                    ditemukan = True

            if not ditemukan:
                print("Nasabah tidak ditemukan.")

        # 5. Edit Data Nasabah
        elif pilihan_admin == "5":
            rekening_edit = input("Masukkan nomor rekening: ")

            if rekening_edit in data_nasabah:
                data = data_nasabah[rekening_edit]

                print("1. Ubah Nama")
                print("2. Ubah Alamat")
                print("3. Ubah Telepon")

                edit = input("Pilih data yang ingin diubah: ")

                if edit == "1":
                    data["nama"] = input("Nama baru: ")
                elif edit == "2":
                    data["alamat"] = input("Alamat baru: ")
                elif edit == "3":
                    data["telepon"] = input("Nomor telepon baru: ")
                else:
                    print("Pilihan tidak tersedia.")
                    continue

                print("Data nasabah berhasil diperbarui!")
                simpan_data()
            else:
                print("Nomor rekening tidak ditemukan.")

        # 6. Hapus Nasabah
        elif pilihan_admin == "6":
            rekening_hapus = input("Nomor rekening yang ingin dihapus: ")

            if rekening_hapus == nomor_rekening:
                print("Rekening utama yang sedang digunakan tidak dapat dihapus.")
            elif rekening_hapus in data_nasabah:
                yakin = input("Yakin ingin menghapus nasabah? (y/n): ")

                if yakin.lower() == "y":
                    del data_nasabah[rekening_hapus]
                    simpan_data()
                    print("Data nasabah berhasil dihapus.")
                else:
                    print("Penghapusan dibatalkan.")
            else:
                print("Nasabah tidak ditemukan.")

        # 7. Kelola Status Rekening
        elif pilihan_admin == "7":
            rekening_status = input("Masukkan nomor rekening: ")

            if rekening_status in data_nasabah:
                data = data_nasabah[rekening_status]

                print("Status sekarang:", data["status"])
                print("1. Aktifkan rekening")
                print("2. Nonaktifkan rekening")

                status_baru = input("Pilih status: ")

                if status_baru == "1":
                    data["status"] = "Aktif"
                    simpan_data()
                    print("Rekening berhasil diaktifkan.")
                elif status_baru == "2":
                    data["status"] = "Nonaktif"
                    simpan_data()
                    print("Rekening berhasil dinonaktifkan.")
                else:
                    print("Pilihan tidak tersedia.")
            else:
                print("Nomor rekening tidak ditemukan.")

        # 8. Lihat Seluruh Transaksi
        elif pilihan_admin == "8":
            print("\n===== SELURUH TRANSAKSI =====")

            ada_transaksi = False

            for rekening, data in data_nasabah.items():
                for transaksi in data["riwayat"]:
                    print("Nasabah :", data["nama"])
                    print("Rekening:", rekening)
                    print("Transaksi:", transaksi)
                    print("--------------------------")
                    ada_transaksi = True

            if not ada_transaksi:
                print("Belum ada transaksi.")

        # 9. Laporan Keuangan Bank
        elif pilihan_admin == "9":
            total_saldo = sum(
                data["saldo"] for data in data_nasabah.values()
            )

            jumlah_transaksi = sum(
                len(data["riwayat"]) for data in data_nasabah.values()
            )

            print("\n===== LAPORAN KEUANGAN BANK =====")
            print("Jumlah nasabah     :", len(data_nasabah))
            print("Total saldo nasabah: Rp", format(total_saldo, ",").replace(",", "."))
            print("Jumlah transaksi   :", jumlah_transaksi)

            with open("laporan_keuangan_bank.txt", "w") as file:
                file.write("===== LAPORAN KEUANGAN BANK =====\n")
                file.write("Jumlah nasabah: " + str(len(data_nasabah)) + "\n")
                file.write("Total saldo: Rp" + str(total_saldo) + "\n")
                file.write("Jumlah transaksi: " + str(jumlah_transaksi) + "\n")

            print("Laporan berhasil disimpan.")

        # 10. Logout Admin
        elif pilihan_admin == "10":
            if nomor_rekening in data_nasabah:
                data = data_nasabah[nomor_rekening]
                nama_nasabah = data["nama"]
                alamat = data["alamat"]
                telepon = data["telepon"]
                saldo = data["saldo"]
                riwayat = data["riwayat"].copy()

            simpan_data()

            waktu_aktivitas = time.time()
            print("Admin berhasil logout.")
            print("Kembali ke menu bank.")

            break   

print ("\n ===login pin===")
print("\n===== LOGIN PIN =====")

kesempatan_pin = 3

while kesempatan_pin > 0:
    pin_masuk = input("Masukkan PIN: ")

    if pin_masuk == pin:
        print("Login berhasil!")
        waktu_aktivitas = time.time()
        break

    else:
        kesempatan_pin -= 1
        print("PIN salah!")
        print("Sisa kesempatan:", kesempatan_pin)

if kesempatan_pin == 0:
    print("Akses ditolak!")
    exit()

def logout_otomatis():
    global waktu_aktivitas

    if time.time() - waktu_aktivitas >= batas_waktu:
        print("\nAnda keluar otomatis karena tidak ada aktivitas.")
        return True
    else:
        return False
while True:

    if logout_otomatis():
        break 
    print ("\n ====MENU BANK===")
    print ("1. Cek Saldo")
    print ("2. Setor Tunai")
    print ("3. Tarik Tunai")
    print ("4. Transfer")
    print ("5. cetak buku tabungan")
    print ("6. pengaturan keamanan")
    print ("7. keluar")
    print ("8. pembayaran")
    print("9. Informasi Profil")
    print("10. Edit Profil")
    print("11. Informasi Nomor Rekening")
    print("12. Buka Rekening Baru")
    print("13. Tutup Rekening")
    print("14. Unduh Laporan Transaksi")
    print("15. Informasi Jenis Tabungan")
    print("16. Admin Pengelola")

    pilihan = input ("pilih menu:")
    waktu_aktivitas = time.time ()
    if pilihan =="1":
        print ("saldo anda: Rp", saldo)
        
    elif pilihan == "2":
        try:
            nominal = int(input("Masukkan uang yang ingin disetor: Rp"))

            if nominal <= 0:
                print("Nominal setor harus lebih dari 0!")

            elif nominal > 100000000:
                print("Nominal setor melebihi batas transaksi!")

            else:
                if konfirmasi_transaksi("Setor Tunai", nominal):
                    saldo += nominal

                    riwayat.append(
                        "Setor tunai Rp" + str(nominal)
                    )

                    print("Setor tunai berhasil!")
                    notifikasi("Setor Tunai", nominal, saldo)

                    data_nasabah[nomor_rekening]["saldo"] = saldo
                    data_nasabah[nomor_rekening]["riwayat"] = riwayat.copy()

                    simpan_data()

                else:
                    print("Setor tunai dibatalkan!")

        except ValueError:
            print("Nominal harus berupa angka!")
        
    elif pilihan == "3":
        try:
            nominal = int(input("Masukkan uang yang ingin ditarik: Rp"))

            if nominal <= 0:
                print("Nominal penarikan harus lebih dari 0!")

            elif nominal > saldo:
                print("Saldo tidak mencukupi!")

            elif nominal > 10000000:
                print("Penarikan melebihi batas maksimal Rp10.000.000!")

            else:
                if konfirmasi_transaksi("Tarik Tunai", nominal):
                    saldo -= nominal

                    riwayat.append(
                        "Tarik tunai Rp" + str(nominal)
                    )

                    print("Penarikan berhasil!")
                    print("Saldo sekarang: Rp", saldo)

                    notifikasi("Tarik Tunai", nominal, saldo)

                    data_nasabah[nomor_rekening]["saldo"] = saldo
                    data_nasabah[nomor_rekening]["riwayat"] = riwayat.copy()

                    simpan_data()

                else:
                    print("Penarikan dibatalkan!")

        except ValueError:
            print("Nominal harus berupa angka!")


    elif pilihan == "4":
        rekening_tujuan = input("Masukkan rekening tujuan: ")

        if not rekening_tujuan.isdigit() or len(rekening_tujuan) != 10:
            print("Nomor rekening tujuan harus 10 digit angka!")

        elif rekening_tujuan == nomor_rekening:
            print("Tidak dapat transfer ke rekening sendiri!")

        elif rekening_tujuan not in data_nasabah:
            print("Rekening tujuan tidak ditemukan!")

        elif data_nasabah[rekening_tujuan]["status"].lower() != "aktif":
            print("Rekening tujuan sedang tidak aktif!")

        else:
            try:
                nominal = int(input("Masukkan jumlah transfer: Rp"))

                if nominal <= 0:
                    print("Nominal transfer harus lebih dari 0!")

                elif nominal > saldo:
                    print("Saldo tidak mencukupi!")

                elif nominal > 50000000:
                    print("Transfer melebihi batas Rp50.000.000!")

                else:
                    if konfirmasi_transaksi(
                        "Transfer",
                        nominal,
                        rekening_tujuan
                    ):
                        # Mengurangi saldo pengirim
                        saldo -= nominal

                        # Menambahkan saldo penerima
                        data_nasabah[rekening_tujuan]["saldo"] += nominal

                        # Menyimpan riwayat pengirim
                        riwayat.append(
                            "Transfer keluar ke " + rekening_tujuan +
                            " Rp" + str(nominal)
                        )

                        # Menyimpan riwayat penerima
                        data_nasabah[rekening_tujuan]["riwayat"].append(
                            "Transfer masuk dari " + nomor_rekening +
                            " Rp" + str(nominal)
                        )

                        # Memperbarui data rekening pengirim
                        data_nasabah[nomor_rekening]["saldo"] = saldo
                        data_nasabah[nomor_rekening]["riwayat"] = riwayat.copy()

                        print("Transfer berhasil!")
                        print("Rekening tujuan:", rekening_tujuan)
                        print("Saldo sekarang: Rp", saldo)

                        notifikasi("Transfer Keluar", nominal, saldo)

                        # Menyimpan perubahan
                        simpan_data()

                    else:
                        print("Transfer dibatalkan!")

            except ValueError:
                print("Nominal transfer harus berupa angka!")


    elif pilihan =="5":
        print ("\n ====cetak buku tabungan ====")
        cetak_buku_tabungan()

    elif pilihan == "6":
        print("\n===== PENGATURAN KEAMANAN =====")
        print("1. Ganti Password")
        print("2. Lihat Username")
        print("3. ganti pin")
        print("4. kembali")

        keamanan = input("Pilih pengaturan: ")

        if keamanan == "1":
            password_lama = input("Masukkan password lama: ")
            if password_lama == password:
                password_baru = input("Masukkan password baru: ")
                if password_baru != "":
                    password = password_baru
                    print("Password berhasil diganti!")
                else:
                    print("Password tidak boleh kosong.")
            else:
                 print("Password lama salah!")
        elif keamanan == "2":
            print("Username Anda:", username)
        elif keamanan == "3":
            pin_lama = input("Masukkan PIN lama: ")
            if pin_lama == pin:
                pin_baru = input("Masukkan PIN baru: ")
                if len(pin_baru) == 4 and pin_baru.isdigit():
                    pin = pin_baru
                    print("PIN berhasil diganti!")
                else:
                    print("PIN harus terdiri dari 4 angka.")
            else:
                print("PIN lama salah!")
        

        elif keamanan == "4":
            print("Kembali ke menu bank.")
        else:
            print("Pilihan tidak tersedia.")

    elif pilihan == "7":
        print("Terima kasih telah menggunakan layanan bank.")
        simpan_data()
        break

    elif pilihan == "8":
        menu_pembayaran()   

    elif pilihan == "9":
        informasi_profil()

    elif pilihan == "10":
        edit_profil()

    elif pilihan == "11":
        informasi_rekening()

    elif pilihan == "12":
        buka_rekening()

    elif pilihan == "13":
        tutup_rekening()

    elif pilihan == "14":
        unduh_laporan()

    elif pilihan == "15":
        informasi_tabungan()
        
    elif pilihan == "16":
        menu_admin()
    else:
        print("Pilihan tidak tersedia.")