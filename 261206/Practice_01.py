"""
11_hydraulic_cooler 자료를 보고 

전체 결측치가 어디에 얼마나 있는지 확인 

각 컬럼의 이상치를 확인하도록 

iqr과 min, max, median, mean을 확인하도록 

결측치 있는 자료에 대한 것들도 모두 .. 

각 컬럼에 만약에 이상치가 있으면 

얼마나 있는지 ... 

=> print 리포트 작성!
"""

import numpy as np

file_path = "/Users/ojw/DataAnalysis5th/261206/11_hydraulic_cooler.csv"
with open(file_path, encoding="utf-8-sig") as f:
    cols = f.readline().strip().split(',')

data = np.genfromtxt(file_path, delimiter=',', skip_header=1, encoding="utf-8")
print(data)
print('=' * 60)
mask = np.isnan(data)
for col_name, count in zip(cols, mask.sum(axis=0)):
    print(f"{col_name} {count}개")
print('=' * 60)
for col_name, d in zip(cols, data.T):
    q1, q3 = np.nanpercentile(d, [25, 75])
    print(f"{col_name} 데이터")
    print(f"최솟값: {np.nanmin(d)}, 최댓값: {np.nanmax(d)}, "
          f"평균값: {np.nanmean(d):.3f}, 중앙값: {np.nanmedian(d)}, IQR: {q3 - q1:.3f}")
    print("-" * 70)