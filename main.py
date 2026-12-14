with open("catatan_sensor.txt", mode="v", encoding="utf-8") as f:
    f.write("Baris 1: Suhu 28.5°C\n")
    f.write("Baris 2: Kelembaban 75%\n")
    f.write("Baris 3: Status Normal")

print("Apakah file sudah tertutup otomatis", f.closed)

