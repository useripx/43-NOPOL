import sys
import time
import random
import string

def mengetik(text, speed=0.1):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()
def cetakPlat(fixed_letters):
    huruf = fixed_letters.upper()
    angka = random.randint(1,9999)
    panjang = random.randint(1,3)
    randomHuruf = ''.join(random.choice(string.ascii_uppercase) for _ in range(panjang))
    nomorplat = f"{huruf} {angka} {randomHuruf}"
    return nomorplat
huruf = input("Masukkan Kode Daerah: ")
huruf = huruf[:3]
hasilcetak = int(input("Masukkan Jumlah yang ingin di cetak: "))
for _ in range(hasilcetak):
    mengetik(cetakPlat(huruf))

input("Tekan enter untuk keluar . . .")