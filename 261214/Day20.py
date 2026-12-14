import pandas as pd
import numpy as np

df = pd.read_csv("data/16_diecasting.csv")

columns = ["실린더압력", "주조압력", "사이클타임", "비스킷두께", "형체력"]
print(df[columns].describe())

# 실린더 압력, 주조 압력의 최속밧, 최대값, 평균, 중앙값
print("최소값\n", df[["실린더압력", "주조압력"]].min())
print("최대값\n", df[["실린더압력", "주조압력"]].max())
print("평균\n", df[["실린더압력", "주조압력"]].mean())
print("중앙값\n", df[["실린더압력", "주조압력"]].median())
print("중앙값\n", df[["실린더압력", "주조압력"]].quantile(0.5))

columns = ["실린더압력", "주조압력"]
summary = df[columns].describe().T
print(summary)

# 각 실린더 압력의 25%와 주조 압력의 25%, 50%, 75% 자료를 추출
print(summary.loc["실린더압력", "25%"])
print(summary.loc["주조압력", ["25%", "50%", "75%"]])

print(df["사이클타임"])
observed_cyc = df.loc[df["사이클타임"].notna()] # df["사이클타임"].notna()
print(observed_cyc)
top_cyc = observed_cyc.sort_values("사이클타임", ascending=False)
print(top_cyc)

# 상태에 따른 사이클 타임의 자료 개수, 평균, 중앙값을 출력
print(df["상태"])
tmp = df.groupby("상태")["사이클타임"].agg(["size", "count", "mean", "median"])
print(tmp)
# --------------------------------------------------
cols = ["실린더압력", "사이클타임", "비스킷두께"]
q = df[cols].quantile([0.25, 0.5, 0.75])
print(q)

iqr = q.loc[0.75] - q.loc[0.25]
print(iqr)

quantiles = q.T.copy()
quantiles.columns = ["Q1", "중앙값", "Q3"]
print(quantiles)
quantiles["IQR"] = iqr
print(quantiles.round(3))

quantiles.to_csv("주조_사분위수.csv", encoding="utf-8", index_label="항목")

# clip
data = pd.DataFrame({'a': [10, 20, 30, 12, 21, 35, 25],
                     'b': ["b1", "b2", "b3", "b4", "b5", "b6", "b7"]})
print(data)
data['c'] = data['a'].clip(10, 30)
print(data)

data = pd.DataFrame({'a': [-10, 20, -30, 12, 21, 35, 25],
                     'b': ["b1", "b2", "b3", "b4", "b5", "b6", "b7"]})
print(data)
data['c'] = data['a'].clip(10, 30)
print(data)

data = pd.DataFrame({'a': [-10, 20, -30, 35, 21, 35, 25, 25],
                     'b': ["b1", "b2", "b3", "b4", "b5", "b6", "b7", "b7"]})
result = data['a'].duplicated()
print(result)

result = data.duplicated()
print(result)

data = pd.DataFrame({'a': [-10, 20, -30, 35, 21, 35, 25, 100],
                     'b': ["b1", "b2", "b3", "b4", "b5", "b6", "b7", "b7"]})
result2 = data.drop_duplicates(subset=['b'], keep="first")
print(result2)

result2 = data.drop_duplicates(subset=['b'], keep="last")
print(result2)

result2 = data.drop_duplicates(subset=['a'], keep="last")
print(result2)

a = pd.Series([10, 11, np.nan, np.nan, np.nan, 12, 15])
print(a.ffill())
print(a.bfill())
print(a.ffill(limit=1))
print(a.bfill(limit=1))