import pandas as pd
import numpy as np

df = pd.DataFrame({"location":["new york", "london"], "event_type": ["login", "file_access"]})

print(type(df))
print(df)
loc = df["location"]
print(type(loc))
print(loc)

df_compressor = pd.read_csv("/Users/ojw/DataAnalysis5th/261202/data/12_metro_compressor.csv")
print(df_compressor)
print(df_compressor.shape)
print(df_compressor.info())

print(df_compressor.head(3))
print(df_compressor.tail(3))

print(df_compressor.sample(3))

var_compress = df_compressor["압축압력"]
print(type(var_compress))
print(var_compress)

data = df_compressor[["측정시각", "압축압력", "배출압력"]]
print(type(data))
print(data)

print("=========")

df = pd.read_csv("/Users/ojw/DataAnalysis5th/261202/data/12_metro_compressor.csv")
sub_df = df[["압축압력", "모터전류", "가동상태", "저장압력"]][:50]
print(sub_df)

sub_df = pd.read_csv("/Users/ojw/DataAnalysis5th/261202/data/12_metro_compressor.csv", 
                 usecols=["압축압력", "모터전류", "가동상태", "저장압력"], 
                 nrows = 50)
print(sub_df)

df = pd.DataFrame({"이름": ['a', 'b', 'c', 'd', 'e', 'f'],
                   "나이": [10, 20, 10, np.nan, 25, np.nan]})
print(df.info())
print(df.head())
df.to_csv("/Users/ojw/DataAnalysis5th/261203/info_v2.csv", encoding="utf-8", index=False)

print(np.__version__)
print(pd.__version__)