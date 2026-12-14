import numpy as np

file_path = "/Users/ojw/DataAnalysis5th/261206/11_hydraulic_cooler.csv"
data = np.genfromtxt(file_path, delimiter=',', skip_header=1, encoding="utf-8", usecols=[0, 1, 3, 5])
print(data)
print('=' * 70)

temp = data[:, 1]
eff = data[:, 2]

z_temp = (temp - temp.mean()) / temp.std()
z_eff = (eff - eff.mean()) / eff.std()

abs_temp = np.abs(z_temp)
abs_eff = np.abs(z_eff)

score = abs_temp + abs_eff
cyc = data[:, 0]
status = data[:, 3]

i = np.argmax(score)
print(f"최고 점수 {i}번({score[i]})")

top = np.argsort(score)[::-1][:3]
print(f"상위 세 시점 {top[0]} {top[1]} {top[2]}")