"""
결측치 처리   
- 배럴온도, 스크루속도의 결측치를 같은 년도와 설비ID 그룹의 평균으로 대치하세요.  
- 해당 그룹의 평균이 결측인 경우 전체 데이터의 해당 컬럼 중앙값으로 대치하세요.  
- 대치 후 결측치 개수를 확인하세요.
"""

import pandas as pd
import numpy as np

df = pd.read_csv("data/equipment.csv")
print(df)
print(df.columns) # ['설비ID', '측정일시', '배럴온도', '스크루속도', '진동값', '압력', '고장여부']
print(df.describe())

df["측정일시"] = pd.to_datetime(df["측정일시"])
print(df.info())
df["년도"] = df["측정일시"].dt.year
print(df)
print('=' * 70)

columns_names = ["배럴온도", "스크루속도"]
mean_data = df.groupby(["설비ID", "년도"])[columns_names].mean()
for col in columns_names:
    group_mean = df.groupby(["년도", "설비ID"])[col].transform('mean')
    df[col] = df[col].fillna(group_mean)
    df[col] = df[col].fillna(df[col].median())

print(df[columns_names].isna().sum())

"""
이상치 처리
- 진동값이 0 미만이거나 100 초과인 데이터는 이상치로 간주합니다.
- 해당 값을 결측치로 변경한 후, 설비ID별 중앙값으로 대치하세요.
"""
print(df["진동값"].isna().sum())
df.loc[(df["진동값"] < 0) | (df["진동값"] > 100), "진동값"] = np.nan
print(df["진동값"])
print(df["진동값"].isna().sum())

group_median = df.groupby("설비ID")["진동값"].transform("median")
df["진동값"] = df['진동값'].fillna(group_median)

df["진동값"] = df["진동값"].fillna(df["진동값"].median)
print(df["진동값"].isna().sum())

"""
파생변수 생성
- 온도차이: 배럴온도에서 설비별 평균 배럴온도를 뺀 값
- 고온여부: 배럴온도가 200C 이상이면 1, 아니면 0
- 고진동여부: 진동값이 50이상이면 1, 아니면 0
"""

b_temp = df["배럴온도"]
print(b_temp)
a_temp = df.groupby("설비ID")["배럴온도"].transform("mean")
print(a_temp)
df["온도차이"] = b_temp - a_temp
print(df["온도차이"])

df["고온여부"] = (df["배럴온도"] >= 200).astype(int)
print(df["고온여부"])

df["고진동여부"] = (df["진동값"] >= 50).astype(int)
print(df["고진동여부"])

"""
그룹별 통계 계산
- 연도 및 설비ID별 배럴온도 평균을 계산하세요.
- 설비ID별 고장 건수를 계산하세요.
- 설비별 고장률(%)을 계산하고 소수점 둘째 자리까지 반올림하세요.
"""
print('=' * 70)
temp_mean = df.groupby("년도")["배럴온도"].transform("mean")
print(temp_mean.mean())
fac_mean = df.groupby("설비ID")["배럴온도"].transform("mean")
print(fac_mean.mean())
print('=' * 70)
is_stuck = df.groupby("설비ID")["고장여부"].sum()
print(is_stuck)
print('=' * 70)
percent = ((is_stuck / df.groupby("설비ID")["고장여부"].count()) * 100).round(2)
print(percent)
print('=' * 70)
group_data = df.groupby(["년도", "설비ID"]).agg(평균온도=("배럴온도", "mean")).reset_index()
print(group_data)
print('=' * 70)
year_eq = df.groupby("설비ID").agg(고장건수=("고장여부", "sum"), 전체건수 = ("고장여부", "count")).reset_index()
print(year_eq)
print('=' * 70)
year_eq["고장률"] = ((year_eq["고장건수"] / year_eq["전체건수"]) * 100).round(2)
print(year_eq["고장률"])

"""
결과 추출
- 고장률이 10% 이상인 설비만 추출하세요.
- 고장률이 높은 순서로 정렬하고 상위 5개를 출력하세요.
"""
filt_eq = year_eq.loc[year_eq["고장률"] >= 10]
print(filt_eq)
print('=' * 70)
sorted_eq = filt_eq.sort_values("고장률", ascending=False).head()
print(sorted_eq)