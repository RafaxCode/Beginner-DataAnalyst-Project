import pandas as pd
import matplotlib.pyplot as plt
import os
os.system("cls")

plantation_idx = ["Provinsi", "Luas Perkebunan", "Kelapa Sawit", "Kelapa", "Karet", "Kopi", "Kakao", "Tebu", "Teh", "Tembakau"]

plantation_data = pd.read_csv("luas_perkebunan.csv")
deforestation_data = pd.read_csv("luas_deforestasi.csv")

print(plantation_data)
input()

#Merapikan data "luas_perkebunan"
new_header = plantation_data.iloc[1]
new_header["38 Provinsi"] = "Provinsi"
plantation_data = plantation_data[3:]
plantation_data.columns = new_header
plantation_data.columns.name = "-"
plantation_data["Kelapa Sawit"] = pd.to_numeric(plantation_data["Kelapa Sawit"], errors="coerce")
plantation_data = plantation_data.drop_duplicates().reset_index(drop=True)
pd.options.display.float_format = '{:g}'.format
plantation_data = plantation_data[plantation_data["Provinsi"].str.strip().str.lower() != "indonesia"].reset_index(drop=True)
plantation_data = plantation_data.reset_index(drop=True)
plantation_data.index += 1

#Merapikan data "luas_deforestasi"
deforestation_data = deforestation_data.iloc[:, range(0, 28, 3)]
tahun = range(2013, 2022)
nama_baru = []
cols = deforestation_data.columns.to_list()
cols[0] = "Total Deforestasi Lahan"

for i in tahun:
    cols[i-2012] = (f"{i}-{i+1}")

deforestation_data.columns = cols
new_header = deforestation_data.iloc[2:]
deforestation_data = deforestation_data.iloc[3:]
deforestation_data = deforestation_data.reset_index(drop=True)
deforestation_data.index += 1
aceh = pd.Series(deforestation_data.loc[1])
aceh = aceh[3::3]


def utama():
    print ("Program menampilkan data")
    input ("Tekan 'Enter untuk menampilkan data perkebunan")
    os.system("cls")
    print(plantation_data)
    input()
    os.system("cls")
    input ("Tekan 'Enter untuk menampilkan data deforestasi")
    os.system("cls")

utama()
print(deforestation_data)
