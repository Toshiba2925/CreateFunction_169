#1
def konversi_suhu(value, suhu):
    if suhu == 'C':
        # Mengonverensi celcius ke fahrenheith
        return (value * 9/5) + 32
    elif suhu == 'F':
        # Mengonverensi fahrenheith ke celcius
        return (value - 32) * 5/9
    else:
        raise ValueError("Suhu tidak valid. Gunakan" " 'C' untuk celcius atau  'F' untuk fahrenheith.")
print(konversi_suhu(200, 'C'))
print(konversi_suhu(38,'F'))

#2
luas_lingkaran = lambda jari_jari: 3.14 * (jari_jari ** 2)

n = float(input("Masukkan nilai jari jari lingkaran: "))

print("Luas lingkaran dengan jjari jari", n, "adalah: ", luas_lingkaran(n))