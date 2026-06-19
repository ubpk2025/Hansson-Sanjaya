import csv

daftar_pesanan = []

try:
    with open("data.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            row_ = row[0].replace('[','').replace(']','').replace("'", '').split(',')
            daftar_pesanan.append([int(row_[0]),row_[1].strip(),row_[2].strip(),int(row_[3]),int(row_[4])])
except:
    pass

print('\nDaftar Pesanan')
print('-----------------------------------------------------')
print('No -> Nama Pemesan -> Tujuan -> Jumlah -> Total Harga')
print('-----------------------------------------------------')
    
harga_tujuan = {
    "Jakarta"       : 150000,
    "Bandung"       : 100000,
    "Semarang"      : 200000,
    "Yogyakarta"    : 250000,
    "Solo"          : 250000,
    "Surabaya"      : 300000
}

for a in daftar_pesanan:
    print(f'{int(a[0])} -> {a[1]} -> {a[2]} -> {int(a[3])}')

print('\nDaftar Harga')
print('---------------')
print('Tujuan -> Harga')
print('---------------')
for a in harga_tujuan.keys():
    print(f'{a} -> {harga_tujuan[a]}')

while True:
    lanjut = input('\nApakah Anda mau lanjut (y/t) : ')
    if lanjut == 'y':
        print('Menu')
        print('1. Create Data')
        print('2. Read Data')
        print('3. Update Data')
        print('4. Delete Data')
        pilih = int(input('\nPilih : '))
        if pilih == 1:
            nama    = input('\nNama Pemesan   : ')
            if nama in [a[1] for a in daftar_pesanan]:
                print('\nNama tidak boleh ada yang sama!!\n')
                continue

            tujuan  = input('Tujuan         : ')
            if tujuan not in harga_tujuan.keys():
                print('\nTujuan tidak terdaftar!!\n')
                continue

            jumlah  = int(input('Jumlah         : '))
            daftar_pesanan.append([0, nama, tujuan, jumlah, harga_tujuan[tujuan] * jumlah])
            print('\nData berhasil ditambahkan!!\n')
        elif pilih == 2:
            print('\nDaftar Pesanan')
            print('-----------------------------------------------------')
            print('No -> Nama Pemesan -> Tujuan -> Jumlah -> Total Harga')
            print('-----------------------------------------------------')
            for a in daftar_pesanan:
                print(f'{a[0]} -> {a[1]} -> {a[2]} -> {a[3]} -> {a[4]}')

        elif pilih == 3:
            pilih_data = int(input('\nPilih nomor yang ingin di update : '))
            if pilih_data > len(daftar_pesanan):
                print('\nNomor tidak terdaftar!!\n')
                continue

            nama_baru   = input('\nNama Baru      : ')
            if nama_baru in [a[1] for a in daftar_pesanan if a[0] != pilih_data]:
                print('\nNama tidak boleh ada yang sama!!\n')
                continue

            tujuan_baru = input('Tujuan Baru    : ')
            if tujuan_baru not in harga_tujuan.keys():
                print('\nTujuan tidak terdaftar!!\n')
                continue
            
            jumlah_baru = int(input('Jumlah Baru    : '))
            for a in daftar_pesanan:
                if a[0] == pilih_data:
                    daftar_pesanan[a[0] - 1][1] = nama_baru
                    daftar_pesanan[a[0] - 1][2] = tujuan_baru
                    daftar_pesanan[a[0] - 1][3] = jumlah_baru
                    daftar_pesanan[a[0] - 1][4] = harga_tujuan[tujuan_baru] * jumlah_baru

            print('\nData berhasil diubah!!\n')
        elif pilih == 4:
            pilih_data = int(input('\nPilih nomor yang ingin di delete : '))
            if pilih_data > len(daftar_pesanan):
                print('\nNomor tidak terdaftar!!\n')
                continue

            daftar_pesanan.pop(pilih_data - 1)
            print('\nData berhasil dihapus!!\n')
        else:
            print('\nHarap masukkan nomor 1-4!!\n')
            continue

        for a, b in enumerate(daftar_pesanan):
            daftar_pesanan[a][0] = a + 1

        with open("data.csv", "w", newline="") as file:
            writer = csv.writer(file)

            for item in daftar_pesanan:
                writer.writerow([item])
    elif lanjut == 't':
        break
    else:
        print('Harap pilih y/t!!\n')
        continue