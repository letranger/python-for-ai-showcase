import pandas as pd
import streamlit as st

st.title("📋 病例查詢")
st.write("用 Pandas 篩選和分組：先選條件，再決定要怎麼統計。")

df = pd.read_csv("data/dengue_tainan.csv")

# ---------- 篩選條件 ----------
st.header("篩選條件")
c1, c2 = st.columns(2)
years = c1.slider("年份範圍", int(df["年份"].min()), int(df["年份"].max()), (2015, 2023))
districts = c2.multiselect("行政區（不選就是全部）", sorted(df["行政區"].unique()))

c3, c4 = st.columns(2)
gender = c3.radio("性別", ["全部", "男", "女"], horizontal=True)
source = c4.radio("感染來源", ["全部", "本土", "境外移入"], horizontal=True)

result = df[(df["年份"] >= years[0]) & (df["年份"] <= years[1])]
if districts:
    result = result[result["行政區"].isin(districts)]
if gender != "全部":
    result = result[result["性別"] == {"男": "M", "女": "F"}[gender]]
if source != "全部":
    result = result[result["是否境外移入"] == {"本土": "否", "境外移入": "是"}[source]]

st.metric("符合條件的病例數", f"{result['確定病例數'].sum():,} 例")

# ---------- 分組統計 ----------
st.header("分組統計")
by = st.selectbox("依什麼分組", ["年份", "行政區", "年齡層", "性別", "血清型", "感染國家"])
summary = (
    result.groupby(by)["確定病例數"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
total = summary["確定病例數"].sum()
if total > 0:
    summary["占比 (%)"] = (summary["確定病例數"] / total * 100).round(1)

st.dataframe(summary, hide_index=True)

# ---------- 原始資料 ----------
st.header("符合條件的資料")
st.write(f"共 {len(result):,} 列，下面顯示前 200 列。")
st.dataframe(result.head(200), hide_index=True)
st.download_button(
    "下載篩選結果（CSV）",
    result.to_csv(index=False).encode("utf-8-sig"),
    file_name="dengue_filtered.csv",
    mime="text/csv",
)
