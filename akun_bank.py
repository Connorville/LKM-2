class AkunBank:
  def __init__(self, nomor, pemilik, saldo_awal):
   self.nomor = nomor 
   self.saldo = saldo_awal
   self.pemilik = pemilik
   self.riwayat = []
  
  def cek_saldo(self):
    print(f"Saldo {self.pemilik}: Rp{self.saldo}")
    
  def tarik_tunai(self, jumlah):
    if jumlah <= self.saldo:
      self.saldo -= jumlah
      self.riwayat.append(f"{self.pemilik} menarik Rp{jumlah}")
    else:
      print("Saldo tidak cukup!")
  
  def transfer(self, tujuan, jumlah):
    if self.saldo >= jumlah and jumlah > 0:
      self.saldo -= jumlah
      tujuan.saldo += jumlah
      self.saldo -= 2500
      self.riwayat.append(f"Transfer Rp{jumlah} ke {tujuan.pemilik} Berhasil!")
    else:
      print("Transfer Gagal: Saldo tidak cukup.")

  def cek_riwayat(self):
    for i in self.riwayat:
      print(self.riwayat)