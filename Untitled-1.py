import numpy as np
import pandas as pd


data_tinggi = [160, 165, 170, 168, 172, 166, 174]


tinggi_series = pd.Series(data_tinggi)


rata_rata = np.mean(data_tinggi)

paling_tinggi = np.max(data_tinggi)
paling_pendek = np.min(data_tinggi)

standar_deviasi = np.std(data_tinggi)

median = np.median(data_tinggi)


print("Data tinggi calon TNI:", data_tinggi)
print("Rata rata tinggi:", rata_rata)
print("Data paling tinggi:", paling_tinggi)
print("Data paling pendek:", paling_pendek)
print("Standar deviasi:", standar_deviasi)
print("Nilai median:", median)

