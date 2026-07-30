
def pilihan():
    pilihan = int(input(" \n 1.Luas segitiga \n 2.Mencetak banyaknya nama: \n Masukkan angka pilihan :"))
    if pilihan == 1:
        a = int(input("alas: "))
        t = int(input("tinggi: "))
        print(f"Luas segitiga adalah: {0.5*a*t}")

    if pilihan == 2:
        nama = str(input("Nama : "))
        start = int(input("start: "))
        end = int(input("end: "))
        inc = int(input("inc: "))

        for i in range(start, end, inc):
            print(f"{i}. {nama}")
    else:
        print("invalid input")

while True:
    pilihan()
    ulang = input('Ulang(Y/n)')
    if ulang == 'y':
        pilihan()
    else:
        break
