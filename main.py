import pandas as pd
import matplotlib as plt
import os

os.system("cls")

plantation_data = pd.read_csv("luas_perkebunan.csv")
deforestation_data = pd.read_csv("luas_deforestasi.csv")


print(plantation_data)
print("\n\n", deforestation_data)