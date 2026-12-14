"""
12_metro_compressor.csv 의 자료를 읽어서  

자료가 index 범위 및 자료의 갯수를  구하고, 각 컬럼의 자료의 타입 및 결측치 여부를 확인한다.
"""

import pandas as pd

file_path = "/Users/ojw/DataAnalysis5th/261206/12_metro_compressor.csv"
df = pd.read_csv(file_path)

print("index 범위:", df.index.min(), "~", df.index.max())
print("자료 개수:", len(df))
print('=' * 70)

print("컬럼별 자료 타입")
print(df.dtypes)
print("=" * 70)

print("컬럼별 결측치")
na = df.isna().sum()
for col in df.columns:
    print(f"{col}: {'있음' if na[col] > 0 else '없음'} ({na[col]}개)")

print("=" * 70)
print("가동상태별 자료 개수")
print(df["가동상태"].value_counts())
print("=" * 70)

print("가동상태별 통계")
cols = ["압축압력", "배출압력", "저장압력", "오일온도"]
stats = df.groupby("가동상태")[cols].agg(["mean", "median", "max", "min"]).round(2)
print(stats.T)

print("=" * 70)
print("압축압력 7.0 이상")
high_comp = df[df["압축압력"] >= 7.0]
print(f"{len(high_comp)}건")
print(high_comp.head())

print("=" * 70)
print("모터전류 3 이상 & 오일온도 80 이상")
hot_motor = df[(df["모터전류"] >= 3) & (df["오일온도"] >= 80)]
print(hot_motor)

print("=" * 70)
print("저장압력 9.0 이상")
abnormal = df[df["저장압력"] >= 9.0]
print(abnormal.head())

abnormal.to_csv("abnormal_data.csv", index=False, encoding="utf-8")
print("abnormal_data.csv 저장 완료")
