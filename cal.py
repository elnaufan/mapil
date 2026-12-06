##KALKULATOR SEDERHANA
ulang = "y"
while ulang == "y":
    print("\n================================")
    print("      Kalkulator Sederhana      ")
    print("      by Thomas Naufan P.        ")
    print("================================")
    print("Pilihan Operasi")
    print("1. +")
    print("2. -")
    print("3. *")
    print("4. /")
    print("5. Keluar")

    operasi = int(input("Masukkan No: "))
    if operasi == 5:
        break
    elif operasi > 5 or operasi < 1:
        print("Pilih 1-5 Yaa BHUBUBB!!")
        break
    else:
        a1 = float(input("Masukkan Angka 1: "))
        a2 = float(input("Masukkan Angka 2: "))

    ##Operasi----
    if operasi == 1:
        hasil = a1 + a2
        print("Hasil dari", a1, "+", a2, "=", hasil)
    elif operasi == 2:
        hasil = a1 - a2
        print("Hasil dari", a1, "-", a2, "=", hasil)
    elif operasi == 3:
        hasil = a1 * a2
        print("Hasil dari", a1, "*", a2, "=", hasil)
    elif operasi == 4:
        if a2 == 0:
            print("Ga bisa dibagi 0 WOIHH!")
        else:
            hasil = a1 / a2
            print("Hasil dari", a1, "/", a2, "=", hasil)
    else:
        break

    ulang = input("Ingin menghitung lagi? (y/n): ")
    print("Terimakasih telah menggunakan kalkulator!")
