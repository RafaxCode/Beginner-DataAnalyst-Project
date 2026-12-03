import pandas as pd
import matplotlib as plt
import os

os.system("cls")

plantation_idx = ["Provinsi", "Luas Perkebunan", "Kelapa Sawit", "Kelapa", "Karet", "Kopi", "Kakao", "Tebu", "Teh", "Tembakau"]

plantation_data = pd.read_csv("luas_perkebunan.csv")
deforestation_data = pd.read_csv("luas_deforestasi.csv")

daftar_provinsi = ["Kalimantan Barat"]

print(plantation_data)