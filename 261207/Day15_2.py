import pandas as pd

file_path = "/Users/ojw/DataAnalysis5th/data/13_diecasting_small.csv"
df = pd.read_csv(file_path, encoding="utf-8")

sort_data = df.sort_values(["주조압력", "실린더압력"])
print(sort_data)

index_data = sort_data = sort_data.sort_index()
print(index_data)

cond = df["설비ID"].str.split('-').str[1] == 'A'
print(len(df[cond]))

# DIE(die-code) - A, B (machine-code)  - 01 02...(die_seq)
data = df["설비ID"].str.split('-')
df['die_code'] = data.str[0]
df["machine_code"] = data.str[1]
df['die_seq'] = data.str[2]
print(df[["die_code", "machine_code", "die_seq"]])

# 설비ID에서 B인 설비만 추려서 출력하시오 (3가지)
print(df[df["설비ID"].str.contains('B')])

data1=df[df['설비ID'].isin(['DIE-B-01', 'DIE-B-02'])]
print(len(data1))

cond=df['설비ID'].str.split('-').str[1]=='B'
print(len(df[cond]))

cond=df['설비ID'].str.contains(r'^DIE-B', regex=True) # 정규표현식

print(len(df[cond]))

cond=df['설비ID'].str.contains('B')
print(len(df[cond]))

file_path = "/Users/ojw/DataAnalysis5th/data/13_diecasting_shot.csv"
df = pd.read_csv(file_path, encoding="utf-8")
sort_data = df.sort_values("비스킷두께", ascending=False)
print(sort_data.head(5))

result = df.nlargest(5, "비스킷두께")
print(result)

# 사이클타임이 짧은 상위 3개
result = df.sort_values("사이클타임", ascending=True).head(3)
print(result)

result2 = df.nsmallest(3, "사이클타임")
print(result2)

# 주조압력이 큰 순서 사이클타임이 긴 자료 상위 4개만 뽑아라
result = df.sort_values(["주조압력", "사이클타임"], ascending=[False, False]).head(4)
print(result)

result = df.nlargest(4, ["주조압력", "사이클타임"])
print(result)

use_df = pd.DataFrame({"name": ["a1", "a2", "a3", "a4"],
                       "age": [10, 15, 20, 21]})
aaa = use_df
aaa.loc[0, "name"] = "test"
print(use_df, aaa)

df_shot = pd.read_csv(file_path)
cond = (df_shot["품질등급"] != "양품") & (df_shot["비스킷두께"] >= 16)
result = df_shot[cond]
sort_df = result.sort_values("비스킷두께", ascending=False).head()
print(sort_df)

df1 = pd.DataFrame({"name": ["a1", "a2"],
                    "age": [10, 20]})
df2 = pd.DataFrame({"name": ["hong"],
                    "age": [15]})
print(df1)
print(df2)

total_df = pd.concat([df1, df2], ignore_index=True)
print(total_df)

total_df2 = pd.concat([df1, df2], axis=1)
print(total_df2)

df1 = pd.DataFrame({"사원": [1, 2, 3, 4],
                    "이름": ["홍길동", "김철수", "김하나", "김지연"]})
df2 = pd.DataFrame({"사원": [1, 3, 2],
                    "급여": [300, 400, 500]})
result = pd.merge(df1, df2, on="사원", how="inner")
print(result)

result = pd.merge(df1, df2, on="사원", how="left")
print(result)

result = pd.merge(df1, df2, on="사원", how="right")
print(result)


log=pd.read_csv("/Users/ojw/DataAnalysis5th/data/13_diecasting_shot.csv")
master=pd.read_csv("/Users/ojw/DataAnalysis5th/data/13_diecasting_master.csv")

log_columns=log.columns.tolist()
master_columns=master.columns.tolist()

print(log_columns)
print(master_columns)