import pandas as pd

"""
13_diecasting_small 의 자료를 DataFrame에 저장하고 해당 어떤 컬럼으로 구성되어 있는지 확인!
자료의 갯수 분포 위에서 부터 자료 3개만 보여주고 밑에서부터 자료 4개만 보여주도록
"""
file_path = "/Users/ojw/DataAnalysis5th/data/13_diecasting_small.csv"
df = pd.read_csv(file_path, encoding="utf-8")
column_names = df.columns.tolist()
print(column_names)
print('-' * 70)
print(df.shape)
print('-' * 70)
df_diecasting_desc = df.describe()
print(df_diecasting_desc)
print('-' * 70)
print(df.head(3))
print(df.tail(4))
print('-' * 70)

"""
품질등급이 불량인 자료를 추출하시오

품질등급이 양품인 자료의 실린더 압력, 주조 압력, 비스킷두께를 추출하시오

전체 자료의 품질 등급이 양품, 불량, 주의 의 자료가 몇개인지 확인해 주세요
"""
defect = df[df["품질등급"] == "불량"]
print(defect)

df[["실린더압력", "주조압력", "비스킷두께"]]
result = df[df["품질등급"] == "양품"][["실린더압력", "주조압력", "비스킷두께", "품질등급"]]
print(result)

df.loc[df["품질등급"] == "양품", ["실린더압력", "주조압력", "비스킷두께"]]

print(df["품질등급"].value_counts())

"""
품질등급이 주의, 불량의 자료들을 추출하시오.
"""
result = df[(df["품질등급"] == "주의") | (df["품질등급"] == "불량")]
print(result)
cond1 = df["품질등급"] == "주의"
cond2 = df["품질등급"] == "불량"
cond = cond1 | cond2
result = df[cond]
print(result)

"""
설비 ID가 DIE-A인 자료의 실린더압력, 주조압력, 품질등급을 추출하시오
"""
print(df["설비ID"].unique())
cond = (df["설비ID"] == "DIE-A-01") | (df["설비ID"] == "DIE-A-02")
result = df[cond]
print(result)

cond = df["설비ID"].isin(["DIE-A-01", "DIE-A-02"])
result = df[cond]

"""
비스킷두께가 16 이상이고 사이클 타임이 25 이상인 자료를 추출하시오
"""
cond = (df["비스킷두께"] >= 16) & (df["사이클타임"] >= 25)
result = df[cond]
print(result)

"""
diecasting_shot 자료를 받아서
1. 비스킷두께가 16 이상인 자료
=> 설비ID와 실린더 압력, 비스킷께, 품질등급을 보여라

2. 품질등급이 불량인 자료의 설비ID, 비스킷두께를 보여라

3. 비스킷두께가 10~16인 자료의 설비ID와 비스킷두께 품질등급을 보여라
"""
file_path = "/Users/ojw/DataAnalysis5th/data/13_diecasting_shot.csv"
df_shot = pd.read_csv(file_path, encoding="utf-8")

# 전체 자료에서 설비ID, 비스킷두께와 사이크타임, 품질등급을 추추하시오
result = df_shot[["설비ID", "비스킷두께", "사이클타임", "품질등급"]]
print(result)

result2 = df_shot.loc[:, ["설비ID", "비스킷두께", "사이클타임", "품질등급"]]
print(result2)

# 설비ID: 1번 인덱스, 비스킷두께: 5번 인덱스, 사이클타임: 4번 인덱스, 품질등급: 7번 인덱스
result3 = df_shot.iloc[:, [1, 5, 4, 7]]
print(result3)

# 품질등급이 주의, 불량인 자료의 설비ID, 비스킷두께, 품질등급을 출력하시오
cond = (df_shot["품질등급"] == "주의") | (df_shot["품질등급"] == "불량")
result = df_shot[cond][["설비ID", "비스킷두께", "품질등급"]]
print(result)

cond2 = df_shot["품질등급"].isin(["주의", "불량"])
result2 = df_shot.loc[cond2, ["설비ID", "비스킷두께", "품질등급"]]
print(result2)

# 사이클타임이 큰 자료부터 순서대로 전체자료를 보여주세요.
df_sort = df_shot.sort_values(by="사이클타임", ascending=False, ignore_index=True)
print(df_sort)

df_sort = df_shot.sort_values(by="사이클타임", ascending=False, ignore_index=True, na_position="first")
print(df_sort)


# 비스킷두께가 두꺼운 것부터 동일 비스킷두께면 사이클타임 순으로 정렬해서 자료를 보여주세요.
df_sort2 = df_shot.sort_values(["비스킷두께", "사이클타임"], ascending=[False, True])
print(df_sort2)

# 품질등급이 양품인 자료의 사이클타임이 작은 자료부터 순서대로(오름차순)
df_sort3 =df_shot[df_shot["품질등급"] == "양품"].sort_values("사이클타임", ascending=True)
print(df_sort3)

# 1.
# cond = df["비스킷두께"] >= 16
# result = df[cond][["설비ID", "실린더압력", "비스킷두께", "품질등급"]]
# print(result)

# 2.
cond = df["품질등급"] == "불량"
