with open("catatan_sensor.txt", mode="w", encoding="utf-8") as f:
    f.write("Baris 1: Suhu 28.5°C\n")
    f.write("Baris 2: Kelembaban 75%\n")
    f.write("Baris 3: Status Normal")

print("Apakah file sudah tertutup otomatis", f.closed)

with open("catatan_sensor.txt", mode="r", encoding="utf-8") as f:
    print("Posisi kursor awal", f.tell())

    baris_pertama = f.readline()
    print("Isi terbaca", baris_pertama.strip())
    print("Posisi kursor setelah baca 1 baris:", f.tell())
    baris_kedua = f.readline()
    print("Isi terbaca", baris_kedua.strip())
    print("Posisi kursor setelah baca 2 baris:", f.tell())
    baris_ketiga = f.readline()
    print("Isi terbaca", baris_ketiga.strip())
    print("Posisi kursor setelah baca 3 baris:", f.tell())

    f.seek(0)
    print("Baca ulang setelah seek(0)", f.readline().strip())