"""
데이터 전처리
용량로 온도  노내 온도 센서오류 코드 9999
=> 결측 처리하도록

선철 생산량 또는 선철 si 함량의 결측치가 있는 행을 제거

용량로 온도가 1300 미만 이거나 1700 초가인 행은 센서 이상치로 보고 제거

고로명의 앞뒤 공백을 제거하고
일자를 datetime 형식으로 변환
월파생 변수를 만든다.

Q. 고로별 평균 선철생산량이 가장 큰 고로명과 그 평균을 소수점 첫째 자리까지 구하시오

선철 si 함량이 0.5 이상인 행을 가지고

년도, 월별 선철 생산량 합계가 가장 큰 년도와 월, 그 합계를 구하시오
"""

import numpy as np
import pandas as pd

df = pd.read_csv("data/operation.csv")
print("원본:", df.shape)

# 1. 용광로온도 센서오류 코드 9999 -> 결측(NaN) 처리
df["용광로온도(℃)"] = df["용광로온도(℃)"].replace(9999, np.nan)
print("온도 9999 -> 결측:", df["용광로온도(℃)"].isna().sum(), "건")

# 2. 선철생산량 또는 선철Si함량이 결측인 행 제거
df = df.dropna(subset=["선철생산량(t)", "선철Si함량(%)"])
print("생산량/Si 결측 제거 후:", df.shape)

# 3. 용광로온도 1300 미만 또는 1700 초과 행 제거 (센서 이상치)
#    NaN은 비교 결과가 False 이므로 조건에 걸리지 않아 그대로 남는다
temp = df["용광로온도(℃)"]
df = df[~((temp < 1300) | (temp > 1700))]
print("온도 이상치 제거 후:", df.shape)

# 4. 고로명 앞뒤 공백 제거
df["고로"] = df["고로"].str.strip()

# 5. 일자를 datetime으로 변환 ('2025-06-18', '2025/06/18' 형식이 섞여 있음)
df["일자"] = pd.to_datetime(df["일자"].str.replace("/", "-"), format="%Y-%m-%d")

# 6. 월 파생 변수
df["월"] = df["일자"].dt.month

df = df.reset_index(drop=True)

print("-" * 40)
df.info()
print(df["고로"].unique())
print(df.head())

mean_by_furnace = df.groupby("고로")["선철생산량(t)"].mean()
print(mean_by_furnace.round(1))
print("최대 고로:", mean_by_furnace.idxmax(), ", 평균:", round(mean_by_furnace.max(), 1))

high_si = df[df["선철Si함량(%)"] >= 0.5].copy()
high_si["년도"] = high_si["일자"].dt.year

sum_by_ym = high_si.groupby(["년도", "월"])["선철생산량(t)"].sum()
year, month = sum_by_ym.idxmax()
print(f"최대: {year}년 {month}월, 합계: {sum_by_ym.max()}")