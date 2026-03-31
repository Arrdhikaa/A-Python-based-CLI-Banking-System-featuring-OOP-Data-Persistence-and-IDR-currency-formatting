import datetime

class account : 
    def __init__(self, pemilik):
        self.pemilik = pemilik
        self.saldo = 0
        self.riwayat = []
    
    def deposit(self, jumlah):
       if jumlah <= 0 :
            print("❌ Jumlah harus lebih dari 0!")
            return
       else:
            self.saldo += jumlah
            time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            message = f"[{time}] Saldo: Rp {self.saldo:,}".replace(',', '.')
            self.riwayat.append(message) 
            with open(f"riwayat_{self.pemilik}.txt", "a") as f:
                f.write(message + "\n")
            print(f"💰 Berhasil! {message}")

    def withdraw(self, jumlah):
        if jumlah <= 0 :
            print("❌ Jumlah harus lebih dari 0!")
            return
        elif self.saldo >= jumlah:
            self.saldo -= jumlah
            time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            message = f"[{time}] Saldo: Rp {self.saldo:,}".replace(',', '.')
            self.riwayat.append(message) 
            with open(f"riwayat_{self.pemilik}.txt", "a") as f:
                f.write(message + "\n")
            print(f"💰 Berhasil! {message}")
        else:
            print(f"⚠️ saldo tidak cukup! Saldo kamu cuma {self.saldo}")


database_bank = {}

try:
    with open("data_bank.txt", "r") as f:
        for baris in f:
            data = baris.strip().split(",")
            nama_nasabah = data[0]
            saldo_nasabah = int(data[1])
            
            akun_lama = account(nama_nasabah)
            akun_lama.saldo = saldo_nasabah
            
            try:
                with open(f"riwayat_{nama_nasabah}.txt", "r") as f_riwayat:
                    for baris_riwayat in f_riwayat:
                        akun_lama.riwayat.append(baris_riwayat.strip())
            except FileNotFoundError:
                pass
            
            database_bank[nama_nasabah] = akun_lama
            
    print("✅ Semua Data & Riwayat berhasil dipulihkan!")
except FileNotFoundError:
    print("📜 Belum ada data simpanan. Memulai bank baru...")

while True:
    print("\n=== Bank ananta toer ===")

    aksi = input("Pilih aksi: 1. Buat Akun | 2. Tabung | 3. Cek Saldo | 4. Tarik | 5. Riwayat Transaksi | 6. Keluar : ")
    if aksi == "1":
        nama = input("masukan nama untuk membuat akun: ")
        database_bank[nama] = account(nama)
        print(f"Akun atas nama {nama} berhasil dibuat!")

    elif aksi == "2":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
            jumlah = int(input("mau setor tunai berapa? "))
            database_bank[nama].deposit(jumlah)
        else:
            print("⚠️ akun tidak ditemukan")

    elif aksi == "3":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
            saldo_sekarang = database_bank[nama].saldo
            time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            print(f"[{time}] 📊 Saldo milik {nama} saat ini: Rp {saldo_sekarang:,}".replace(',', '.'))
        else:
            print("⚠️ saldo tidak ada")
        pass

    elif aksi == "4":
        nama = input("masukan nama akun: ")
        if nama in database_bank:
           jumlah = int(input("mau tarik tunai berapa? "))
           database_bank[nama].withdraw(jumlah)
        else:
            print("⚠️ Akun tidak ditemukan!")
    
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

    elif aksi == "6":
        print("menyimpan data user...")
        with open("data_bank.txt", "w") as f:
            for nama, account in database_bank.items():
                f.write(f"{nama},{account.saldo}\n")
        print("Terima kasih sudah menggunakan Bank ananta toer!")
        break