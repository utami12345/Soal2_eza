while True:
    print("\n=== PROGRAM KASIR TOKO ===")
    nama_barang = input("Masukkan nama barang: ")
    jumlah = int(input("Masukkan jumlah barang: "))
    harga = float(input("Masukkan harga satuan: "))

    subtotal = jumlah * harga
    diskon_persen = 0

    if subtotal >= 500000:
        diskon_persen = 25
    elif subtotal >= 250000:
        diskon_persen = 15
    elif subtotal >= 100000:
        diskon_persen = 10

    nominal_diskon = subtotal * (diskon_persen / 100)
    total_setelah_diskon = subtotal - nominal_diskon
    pajak = total_setelah_diskon * 0.11
    total_akhir = total_setelah_diskon + pajak

    print("\n" + "="*35)
    print("        STRUK PEMBAYARAN       ")
    print("="*35)
    print(f"Nama Barang      : {nama_barang}")
    print(f"Harga Satuan     : Rp{harga:,.0f}")
    print(f"Jumlah           : {jumlah}")
    print("-" * 35)
    print(f"SUBTOTAL         : Rp{subtotal:,.0f}")
    print(f"DISKON ({diskon_persen}%)     : (Rp{nominal_diskon:,.0f})")
    print(f"TOTAL            : Rp{total_setelah_diskon:,.0f}")
    print(f"PAJAK (11%)      : Rp{pajak:,.0f}")
    print("-" * 35)
    print(f"TOTAL AKHIR      : Rp{total_akhir:,.0f}")
    print("="*35)

    ulangi = input("\nAda transaksi lagi? (y/n): ").lower()
    if ulangi != 'y':
        print("Terima kasih telah berkunjung!")
        break
