import pandas as pd

df = pd.read_csv("/Users/ojw/DataAnalysis5th/data/14_hydraulic.csv")

pt = pd.pivot_table(
    df,
    index=["result", "냉각기상태"],
    columns="운전부하",
    values="온도",
    aggfunc="max",
    margins=True,
    margins_name="전체 최대값",
).round(2)
print("[pivot_table]")
print(pt, "\n")

ct = pd.crosstab(
    index=[df["result"], df["냉각기상태"]],
    columns=df["운전부하"],
    values=df["온도"],
    aggfunc="max",
    margins=True,
    margins_name="전체 최대값",
).round(2)
print("[crosstab]")
print(ct, "\n")

gb = df.groupby(["result", "냉각기상태", "운전부하"])["온도"].max().unstack()
gb["전체 최대값"] = gb.max(axis=1)
gb.loc[("전체 최대값", ""), :] = gb.max()
gb = gb.round(2)
print("[groupby]")
print(gb)
