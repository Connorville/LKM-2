from akun_bank import AkunBank

akun1 = AkunBank("123", "Hafidz", 5000)
akun2 = AkunBank("234", "Almira", 5000)

akun1.transfer(akun2,2500)
akun2.transfer(akun1,5000)
print(' ')
akun1.cek_saldo()
akun2.cek_saldo()
akun1.cek_riwayat()
akun2.cek_riwayat()