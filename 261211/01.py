import pandas as pd
import numpy as np

df = pd.DataFrame({
    'sensor_id': ['S1', 'S1', 'S1', 'S2', 'S2', 'S2'],
    'temperature': [25.0, 26.0, np.nan, 24.0, 100.0, 25.0],
    'pressure': [100, 102, 101, 98, np.nan, 99],
    'vibration': [0.2, 0.3, 0.2, 0.4, 5.0, 0.3]
})

# 데이터 행과 열의 갯수
print('행',df.shape[0], '열',df.shape[1])
print(df.shape)
columns=df.columns

print('컬럼명', columns)
print('---------------')

# 결측치 갯수
print('결측치')
print(df.isna().sum())
print('---------------')
# temperatature 열 평균
print('temperature의 평균')
print(df['temperature'].mean())
print('---------------')

# 센서별 pressure 평균
print('각 group의  pressure 평균')
group_data=df.groupby(by='sensor_id')['pressure'].mean()
print(group_data)
print('---------------')

# temperature, pressure, vibration 열의 결측치 개수를 각각 구하시오.
print(df[['temperature', 'pressure', 'vibration']].isna().sum())

# temperature의 결측치를 해당 열의 중앙값으로 대체하시오.
df['temperature'] = df['temperature'].fillna(df['temperature'].median())

# pressure의 결측치를 해당 열의 평균으로 대체하시오.
df['pressure'] = df['pressure'].fillna(df['pressure'].mean())

# vibration 값이 1.0보다 큰 행만 추출하시오.
print(df[df['vibration'] > 1.0])

# temperature가 30도 이상인 행의 sensor_id, temperature 열만 출력하시오.
print(df.loc[df['temperature'] >= 30, ['sensor_id', 'temperature']])

# 센서별 온도 평균을 구하시오.
print(df.groupby('sensor_id')['temperature'].mean())

# temperature, pressure, vibration 열의 결측치 개수를 각각 구하시오.
df[["temperature", "pressure", "vibration"]].isna().sum()