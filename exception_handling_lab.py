
# 1. Pembuatan Program (Custom Exception)
# Membuat Custom Exception Class yang mewarisi dari kelas Exception bawaan Python
class SaldoMinimalError(Exception):
    """Exception yang dilemparkan ketika penarikan melebihi batas saldo minimal."""
    def __init__(self, pesan="Penarikan gagal! Saldo Anda tidak mencukupi atau melewati batas minimal saldo tersisa."):
        self.pesan = pesan
        super().__init__(self.pesan)


# 2. Membuat Class Utama dengan logika validasi
class RekeningBank:
    def __init__(self, pemilik, saldo_awal, saldo_minimal=50000):
        self.pemilik = pemilik
        self.saldo = saldo_awal
        self.saldo_minimal = saldo_minimal

    def tarik_tunai(self, jumlah):
        print(f"\n--- Memproses penarikan tunai sebesar: Rp{jumlah:,} ---")
        
        # Logika validasi menggunakan kata kunci raise untuk memicu custom exception
        if self.saldo - jumlah < self.saldo_minimal:
            raise SaldoMinimalError(
                f"Transaksi Ditolak! Sisa saldo setelah penarikan harus minimal Rp{self.saldo_minimal:,}. "
                f"Saldo Anda saat ini: Rp{self.saldo:,}."
            )
        
        self.saldo -= jumlah
        print(f"Penarikan berhasil! Saldo Anda saat ini: Rp{self.saldo:,}")


# 3. Implementasi Try-Except-Finally
if __name__ == "__main__":
    # Inisialisasi objek bank dengan saldo awal Rp200,000 dan saldo minimal Rp50,000
    akun_budi = RekeningBank(pemilik="Budi", saldo_awal=200000, saldo_minimal=50000)

    # Uji Coba 1: Penarikan yang aman/valid
    try:
        akun_budi.tarik_tunai(100000) # Sisa saldo Rp100,000 (Aman, di atas Rp50,000)
    except SaldoMinimalError as e:
        print(f"Terjadi Kesalahan: {e}")
    finally:
        print("Pesan Sistem: Proses pemeriksaan transaksi 1 telah selesai dilakukan.")

    # Ujek Coba 2: Penarikan yang memicu Custom Exception
    try:
        # Penarikan Rp70,000 akan membuat sisa saldo menjadi Rp30,000 (Kurang dari Rp50,000)
        akun_budi.tarik_tunai(70000) 
    except SaldoMinimalError as e:
        print(f"Terjadi Kesalahan: {e}")
    finally:
        # Blok finally untuk menampilkan pesan bahwa proses pemeriksaan telah selesai
        print("Pesan Sistem: Proses pemeriksaan transaksi 2 telah selesai dilakukan.")