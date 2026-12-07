import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# 讓 Matplotlib 能顯示中文：依序找電腦裡有的字型
plt.rcParams["font.sans-serif"] = [
    "PingFang TC", "Heiti TC", "Arial Unicode MS", "Microsoft JhengHei",
    "Noto Sans CJK TC", "Noto Sans CJK JP",
]
plt.rcParams["axes.unicode_minus"] = False

st.title("📊 疫情圖表")
st.write("用 Matplotlib 畫圖：選一種圖，再調整選項。")

df = pd.read_csv("data/dengue_tainan.csv")
df["發病日"] = pd.to_datetime(df["發病日"])
df["週"] = df["發病日"].dt.isocalendar().week.astype(int)
df["月"] = df["發病日"].dt.month

kind = st.selectbox(
    "圖表",
    ["每年病例數（長條圖）", "兩次大流行比一比（折線圖）", "各行政區病例數（橫條圖）",
     "年齡層分布（長條圖）", "幾月最多（長條圖）"],
)

fig, ax = plt.subplots(figsize=(10, 4.5))

if kind == "每年病例數（長條圖）":
    log = st.checkbox("用對數刻度（小的年份才看得到）", value=True)
    yearly = df.groupby("年份")["確定病例數"].sum()
    ax.bar(yearly.index, yearly.values, color="#c0392b")
    if log:
        ax.set_yscale("log")
    ax.set_xlabel("年份")
    ax.set_ylabel("確定病例數")
    ax.set_title("臺南市每年登革熱確定病例數")

elif kind == "兩次大流行比一比（折線圖）":
    years = st.multiselect("要比較的年份", sorted(df["年份"].unique()), default=[2015, 2023])
    for y in years:
        weekly = df[df["年份"] == y].groupby("週")["確定病例數"].sum()
        ax.plot(weekly.index, weekly.values, marker="o", markersize=3, label=f"{y} 年")
    ax.set_xlabel("週")
    ax.set_ylabel("每週確定病例數")
    ax.set_title("每週病例數")
    if years:
        ax.legend()

elif kind == "各行政區病例數（橫條圖）":
    year = st.selectbox("年份", ["全部"] + sorted(df["年份"].unique(), reverse=True))
    top = st.slider("顯示前幾名", 5, 37, 10)
    data = df if year == "全部" else df[df["年份"] == year]
    by_dist = data.groupby("行政區")["確定病例數"].sum().sort_values().tail(top)
    ax.barh(by_dist.index, by_dist.values, color="#2980b9")
    ax.set_xlabel("確定病例數")
    ax.set_title(f"病例最多的 {top} 個行政區（{year}）")
    fig.set_size_inches(10, max(4.5, top * 0.35))

elif kind == "年齡層分布（長條圖）":
    order = ["0", "1", "2", "3", "4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34",
             "35-39", "40-44", "45-49", "50-54", "55-59", "60-64", "65-69", "70+"]
    by_age = df.groupby("年齡層")["確定病例數"].sum()
    by_age = by_age.reindex([a for a in order if a in by_age.index]).dropna()
    ax.bar(by_age.index, by_age.values, color="#27ae60")
    ax.set_xlabel("年齡層")
    ax.set_ylabel("確定病例數")
    ax.set_title("各年齡層病例數（1998 年至今）")
    ax.tick_params(axis="x", rotation=45)

else:
    by_month = df.groupby("月")["確定病例數"].sum().reindex(range(1, 13), fill_value=0)
    ax.bar(by_month.index, by_month.values, color="#8e44ad")
    ax.set_xticks(range(1, 13))
    ax.set_xlabel("發病月份")
    ax.set_ylabel("確定病例數")
    ax.set_title("各月份病例數（1998 年至今）")

ax.grid(axis="both", alpha=0.3)
fig.tight_layout()
st.pyplot(fig)
