import pandas as pd

proc_df=pd.read_csv('data/15_사출성형_공정.csv', encoding='utf-8')
log_df =pd.read_csv('data/15_사출성형_로그.csv', encoding='utf-8')

print(proc_df)
print(proc_df.shape)
print(log_df.shape)
print(proc_df.columns)
print(proc_df.dtypes)
print(proc_df['사출기'].value_counts())