import pandas as pd
import matplotlib.pyplot as plt
import os
import textwrap
os.system("cls")

plantation_idx = ["Provinsi", "Luas Perkebunan", "Kelapa Sawit", "Kelapa", "Karet", "Kopi", "Kakao", "Tebu", "Teh", "Tembakau"]

plantation_data = pd.read_csv("luas_perkebunan.csv")

#Merapikan data "luas_perkebunan"
new_header = plantation_data.iloc[1]
new_header["38 Provinsi"] = "Provinsi"
plantation_data = plantation_data[3:]
plantation_data.columns = new_header
plantation_data.columns.name = "-"
plantation_data["Kelapa Sawit"] = pd.to_numeric(plantation_data["Kelapa Sawit"], errors="coerce")
plantation_data = plantation_data.drop_duplicates().reset_index(drop=True)
plantation_data = plantation_data.sort_values("Kelapa Sawit", ascending=False).reset_index(drop=True)
pd.options.display.float_format = '{:g}'.format
plantation_data = plantation_data[plantation_data["Provinsi"].str.strip().str.lower() != "indonesia"].reset_index(drop=True)
plantation_data = plantation_data.reset_index(drop=True)
plantation_data.index += 1

#Merapikan data "luas_deforestasi"
deforestation_data = pd.read_csv(
    "luas_deforestasi.csv",
    skiprows=4,                
    nrows=33,                  
    header=None,
    usecols=range(0, 28, 3),
    thousands=",",
    na_values="-",
)
deforestation_data.columns = ["Provinsi"] + [f"{y}-{y+1}" for y in range(2013, 2022)]
deforestation_data["Provinsi"] = deforestation_data["Provinsi"].str.strip()
deforestation_data = deforestation_data.sort_values("2021-2022", ascending=False).reset_index(drop=True)
deforestation_data.index += 1

def utama():
    print ("Program menampilkan data")
    input ("Tekan 'Enter untuk menampilkan data perkebunan")
    os.system("cls")
    print(plantation_data)
    input()
    os.system("cls")
    input ("Tekan 'Enter untuk menampilkan data deforestasi")
    os.system("cls")
    print(deforestation_data)

plantation_data = plantation_data[0:5]

x = plantation_data["Provinsi"]
y = plantation_data["Kelapa Sawit"]
plantation_colors = ["#2E7D32", "#F9A825", "#EF6C00", "#1565C0", "#6A1B9A"]

plt.figure(figsize=(12,12))

plt.bar(x, y, color=plantation_colors)
plt.title("5 Provinsi Penghasil Kelapa Sawit Terbesar (2022)")
plt.xlabel("Provinsi")
plt.ylabel("Kelapa Sawit")

plt.show()

deforestation_data = deforestation_data[0:5]

x = deforestation_data["Provinsi"]
y = deforestation_data["2021-2022"]
deforestation_colors = ["#C62828", "#AD1457", "#4E342E", "#00838F", "#546E7A"]

plt.figure(figsize=(12,12))

plt.bar([textwrap.fill(nama, 15) for nama in x], y, color=deforestation_colors)
plt.title("Jumlah Deforestasi Lahan Tahun 2021-2022")
plt.xlabel("Provinsi")
plt.ylabel("Wilayah Deforestasi")

plt.show()

