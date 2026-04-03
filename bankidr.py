import datetime # Memanggil modul untuk mencatat waktu transaksi
import random   # Memanggil modul untuk menghasilkan nomor rekening acak

# Class account: "Cetakan" atau blueprint untuk setiap akun nasabah
class account : 
    def __init__(self, pemilik, pin, norek = None):
        self.pemilik = pemilik   # Menyimpan nama pemilik akun
        self.saldo = 0           # Saldo awal diset ke 0
        self.riwayat = []        # List kosong untuk menyimpan catatan transaksi di memori
        self.pin = pin           # Menyimpan PIN akun (string)
        
        # Logika pembuatan nomor rekening otomatis
        if norek is None:
            # Generate 10 digit angka acak jika nasabah baru
            self.norek = str(random.randint(1000000000, 9999999999))
        else:
            self.norek = norek   # Menggunakan nomor rekening lama jika loading dari file
    
    # Method untuk menambah saldo (Setor Tunai)
    def deposit(self, jumlah):
       if jumlah <= 0 :
            print("❌ Jumlah harus lebih dari 0!")
            return
       else:
            self.saldo += jumlah # Menambah saldo
            time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            message = f"[{time}] Saldo: Rp {self.saldo:,}".replace(',', '.')
            self.riwayat.append(message) # Simpan ke list riwayat di RAM
            # Simpan transaksi langsung ke file TXT riwayat nasabah
            with open(f"riwayat_{self.pemilik}.txt", "a") as f:
                f.write(message + "\n")
            print(f"💰 Berhasil! {message}")

    # Method untuk mengurangi saldo (Tarik Tunai)
    def withdraw(self, jumlah):
        if not self.verified_pin(): # Verifikasi PIN sebelum tarik
            return
        if jumlah <= 0 :
            print("❌ Jumlah harus lebih dari 0!")
            return
        elif self.saldo >= jumlah:
            self.saldo -= jumlah # Mengurangi saldo
            time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            message = f"[{time}] Saldo: Rp {self.saldo:,}".replace(',', '.')
            self.riwayat.append(message) 
            with open(f"riwayat_{self.pemilik}.txt", "a") as f:
                f.write(message + "\n")
            print(f"💰 Berhasil! {message}")
        else:
            print(f"⚠️ saldo tidak cukup! Saldo kamu cuma {self.saldo}")
    
    # Method internal untuk mengecek PIN
    def verified_pin(self):
        input_pin = input("🔐 Masukkan 6 digit PIN Anda: ")
        if input_pin == self.pin:
            return True # PIN Benar
        else:
            print("❌ PIN Salah! Akses ditolak.")
            return False # PIN Salah

    # Method untuk transfer antar-objek akun
    def transfer(self, penerima, jumlah):
        if not self.verified_pin():
            return
        if jumlah <= 0 :
            print("❌ Jumlah transfer harus lebih dari 0!")
            return
        if self.saldo < jumlah:
            print(f"⚠️ Saldo tidak cukup! Saldo Anda: Rp {self.saldo:,}".replace(',', '.'))
            return
        
        # Proses perpindahan saldo antar objek
        self.saldo -= jumlah
        penerima.saldo += jumlah
        time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")

        # Mencatat di riwayat pengirim
        pesan_pengirim = f"[{time}] Transfer ke {penerima.pemilik}: -Rp {jumlah:,} | Saldo: Rp {self.saldo:,}".replace(',', '.')
        self.riwayat.append(pesan_pengirim)
        with open(f"riwayat_{self.pemilik}.txt", "a") as f:
            f.write(pesan_pengirim + "\n")

        # Mencatat di riwayat penerima
        pesan_penerima = f"[{time}] Terima dari {self.pemilik}: +Rp {jumlah:,} | Saldo: Rp {penerima.saldo:,}".replace(',', '.')
        penerima.riwayat.append(pesan_penerima)
        with open(f"riwayat_{penerima.pemilik}.txt", "a") as f:
            f.write(pesan_penerima + "\n")

        print(f"✅ Berhasil transfer Rp {jumlah:,} ke {penerima.pemilik}!".replace(',', '.'))


# Variabel database utama (Menyimpan semua objek akun dalam dictionary)
database_bank = {}

# --- BAGIAN LOADING DATA (Memulihkan data dari file TXT saat program start) ---
try:
    with open("data_bank.txt", "r") as f:
        for baris in f:
            data = baris.strip().split(",")
            nama_nasabah = data[0]
            saldo_nasabah = int(data[1])
            pin_nasabah = data[2]
            norek_nasabah = data[3]
            
            # Membuat ulang objek akun dari data TXT
            akun_lama = account(nama_nasabah, pin_nasabah, norek_nasabah)
            akun_lama.saldo = saldo_nasabah
            
            # Memulihkan file riwayat masing-nasabah jika ada
            try:
                with open(f"riwayat_{nama_nasabah}.txt", "r") as f_riwayat:
                    for baris_riwayat in f_riwayat:
                        akun_lama.riwayat.append(baris_riwayat.strip())
            except FileNotFoundError:
                pass
            
            # Masukkan objek ke database dictionary
            database_bank[nama_nasabah] = akun_lama
            
    print("✅ Semua Data & Riwayat berhasil dipulihkan!")
except FileNotFoundError:
    print("📜 Belum ada data simpanan. Memulai bank baru...")

# --- LOOP MENU UTAMA ---
while True:
    print("\n=== Bank ananta toer ===")

    aksi = input("Pilih aksi: 1. Buat Akun | 2. Tabung | 3. Cek Saldo | 4. Tarik | 5. Riwayat Transaksi | 6. Transfer | 7. Keluar : ")
    
    # AKSI 1: Membuat akun baru
    if aksi == "1":
        nama = input("masukan nama untuk membuat akun: ")
        new_pin = input("Tentukan 6 digit PIN akun Anda: ")
        if len(new_pin) == 6 and new_pin.isdigit():
            baru = account(nama, new_pin) # Membuat objek akun baru
            database_bank[nama] = baru
            print(f"Akun atas nama {nama} berhasil dibuat! 💳 Nomor Rekening Anda: {baru.norek}")
        else:
            print("❌ PIN harus 6 digit angka!")

    # AKSI 2: Setor tunai
    elif aksi == "2":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
            jumlah = int(input("mau setor tunai berapa? "))
            database_bank[nama].deposit(jumlah)
        else:
            print("⚠️ akun tidak ditemukan")

    # AKSI 3: Cek saldo (Wajib PIN)
    elif aksi == "3":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
            if database_bank[nama].verified_pin():
                saldo_sekarang = database_bank[nama].saldo
                time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
                print(f"[{time}] 📊 Saldo milik {nama} saat ini: Rp {saldo_sekarang:,}".replace(',', '.'))
        else:
            print("⚠️ Akun tidak ditemukan!")

    # AKSI 4: Tarik tunai (Wajib PIN)
    elif aksi == "4":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
            jumlah = int(input("mau tarik tunai berapa? "))
            database_bank[nama].withdraw(jumlah)
        else:
            print("⚠️ Akun tidak ditemukan!")
    
    # AKSI 5: Melihat daftar transaksi
    elif aksi == "5":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
            print(f"\n=== RIWAYAT TRANSAKSI {nama.upper()} ===")
            catatan = database_bank[nama].riwayat
            if not catatan:
                print("Belum ada transaksi.")
            else:
                for i, baris_pesan in enumerate(catatan, 1):
                    print(f"{i}. {baris_pesan}")
        else:
            print("⚠️  Akun tidak ditemukan!")

    # AKSI 6: Transfer antar-rekening
    elif aksi == "6":
        nama_pengirim = input("Masukkan nama Anda: ")
        
        if nama_pengirim in database_bank:
            rek_tujuan = input("Masukkan Nomor Rekening Tujuan: ")
            
            # Logika mencari objek penerima berdasarkan nomor rekening
            penerima = None
            for akun in database_bank.values():
                if akun.norek == rek_tujuan: 
                    penerima = akun
                    break
            
            if penerima:
                if penerima.pemilik == nama_pengirim:
                    print("❌ Tidak bisa transfer ke rekening sendiri!")
                else:
                    try:
                        nominal = int(input(f"Transfer ke {penerima.pemilik}. Jumlah: "))
                        # Memanggil method transfer dari objek pengirim ke objek penerima
                        database_bank[nama_pengirim].transfer(penerima, nominal)
                    except ValueError:
                        print("❌ Masukkan angka yang valid!")
            else:
                print("⚠️ Nomor rekening tidak ditemukan!")
        else:
            print("⚠️ Nama pengirim tidak terdaftar!")

    # AKSI 7: Keluar dan simpan data secara permanen
    elif aksi == "7":
        print("menyimpan data user...")
        with open("data_bank.txt", "w") as f:
            for nama, account_obj in database_bank.items():
                # Format: Nama, Saldo, PIN, No Rekening
                f.write(f"{nama},{account_obj.saldo},{account_obj.pin},{account_obj.norek}\n")
        print("Terima kasih sudah menggunakan Bank ananta toer!")
        break