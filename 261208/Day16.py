import pandas as pd
import numpy as np

df=pd.read_csv('/Users/ojw/DataAnalysis5th/data/13_diecasting_shot.csv', encoding='utf-8')
df.info()

#print(df.shape)
#print(df['품질등급'])

#print(df.columns)
print(df['품질등급'].unique()) #['양품' '주의' '불량']

# 1, value_counts
result = df['품질등급'].value_counts()
print(result)
print('===========================')
#2.  다른 방법 ?
column_list=df['품질등급'].unique()

#print(type(column_list))

# for item in column_list:
#    data_count=(df['품질등급']==item).sum()
#    print(f'{item}:{data_count}')

data_counts=[]
for item in column_list:
   data_count=(df['품질등급']==item).sum()
   data_counts.append(data_count)

d=dict(zip(column_list, data_counts))
print(d)


df = pd.read_csv("/Users/ojw/DataAnalysis5th/data/14_hydraulic.csv")
print(df.shape)
print(df.columns)
print(df.info())

df['냉각기상태'].value_counts()
df['밸브상태'].value_counts()
df['result'].value_counts()

df['냉각기상태'].value_counts(normalize=True)
df['밸브상태'].value_counts(normalize=True)
df['result'].value_counts(normalize=True)

df['냉각기상태'].value_counts(dropna=False)
df['밸브상태'].value_counts(dropna=False)
df["result"].value_counts(dropna=False)

df['밸브상태'].isna().sum()
df['냉각기상태'].isna().sum()
df['result'].isna().sum()

# name, age, dept
use_df = pd.DataFrame([["홀길동", 20, 'a'],
              ["김하나", 12, 'b'],
              ["박한솔", 25, 'a'],
              ["aaa", 10, np.nan]], columns=["name", "age", "dept"])
print(use_df)
print(use_df['dept'].value_counts(dropna=False))

# 실습
df = pd.read_csv("/Users/ojw/DataAnalysis5th/data/14_hydraulic.csv")
print(df.columns)

valve_cond = df["밸브상태"]
print(valve_cond)
print(valve_cond.value_counts())

load = df["운전부하"]
print(load)
print(load.value_counts())

for counts in [valve_cond.value_counts(), load.value_counts()]:
   print("최대값", counts[counts == counts.max()])
   print("최소값", counts[counts == counts.min()])

value_data = valve_cond.value_counts()