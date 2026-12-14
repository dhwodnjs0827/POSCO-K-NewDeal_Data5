"""
데이터에는 설비별 센서 측정값과 고장 여부가 기록되어 있습니다. 다음 작업을 수행하세요.  
 
작업 1 — 중복 데이터 제거
1. equipment.csv를 읽어와서  
복사본으로 사용한다. 
2. 측정일시를 날짜형으로 변환합니다.
3. 설비ID, 측정일시(연도-월)가 같은 경우 마지막 행만 남깁니다.
4. 제거된 행의 개수를 dup_count에 저장합니다
"""
import pandas as pd
import numpy as np

df = pd.read_csv("data/equipment.csv").copy()
print(df.columns.unique())

df["측정일시"] = pd.to_datetime(df["측정일시"])
df["측정일시"] = df["측정일시"].dt.to_period("M")
print(df["측정일시"])
print('=' * 70)
origin_count = df["설비ID"].count()
print(origin_count)
print('=' * 70)
df = df.drop_duplicates(subset=["설비ID", "측정일시"], keep="last")
drop_count = df["설비ID"].count()
print(drop_count)
print('=' * 70)
dup_count = origin_count - drop_count
print(dup_count)

"""
결측치 처리
1. 배럴온도는 설비별 중앙값으로 대치합니다.
2. 스크루속도는 설비별 평균으로 대치합니다.
3. 압력은 설비별 시간순 직전 유효값으로 대치합니다.
4. 남은 결측치는 해당 컬럼의 전체 중앙값으로 대치합니다.
"""
print('=' * 70)
df = pd.read_csv("data/equipment.csv").copy()
median_data = df.groupby("설비ID")["배럴온도"].transform("median")
print(median_data)
df["배럴온도"] = df["배럴온도"].fillna(median_data)
print(df["배럴온도"])
print('=' * 70)
mean_data = df.groupby("설비ID")["스크루속도"].transform("mean")
df["스크루속도"] = df["스크루속도"].fillna(mean_data)
print(df["스크루속도"])
print('=' * 70)
df["압력"] = df["압력"].ffill()
print(df["압력"])
print('=' * 70)
median = df["진동값"].median()
df["진동값"] = df["진동값"].fillna(median)
print(df["진동값"])