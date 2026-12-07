import pandas as pd
import streamlit as st

STUDENT_ID = "老師示範版（完整成果）"

df = pd.read_csv("data/dengue_tainan.csv")

st.title("🦟 臺南登革熱觀察站")
st.caption(f"作者：{STUDENT_ID}")

left, right = st.columns([2, 1])

with left:
    st.header("這個網站在看什麼")
    st.write(
        "登革熱是靠蚊子傳播的疾病，臺南是全臺灣病例最多的縣市之一。"
        "這個網站用疾病管制署公開的病例資料，"
        "看臺南從 1998 年到現在，哪幾年、哪些行政區的疫情最嚴重。"
    )
    with st.expander("我為什麼選這個主題"):
        st.write(
            "2015 年和 2023 年臺南都爆發過兩萬例以上的登革熱，"
            "學校也常常宣導清除積水容器。"
            "我想知道這兩次疫情到底有多大，跟平常的年份差多少。"
        )

with right:
    st.metric("病例總數", f"{df['確定病例數'].sum():,} 例")
    st.metric("資料年份", f"{df['年份'].min()}–{df['年份'].max()}")
    st.metric("行政區數", f"{df['行政區'].nunique()} 區")

st.header("這個網站有什麼")
st.write("每一頁對應這學期的一個主題，從左邊的選單也可以進去。")
c1, c2, c3 = st.columns(3)
with c1:
    st.page_link("pages/p1_numpy.py", label="疫情計算機（NumPy）", icon="🔢")
    st.page_link("pages/p2_pandas.py", label="病例查詢（Pandas）", icon="📋")
with c2:
    st.page_link("pages/p3_charts.py", label="疫情圖表（Matplotlib）", icon="📊")
    st.page_link("pages/p4_crawler.py", label="最新疫情（網路爬蟲）", icon="🌐")
with c3:
    st.page_link("pages/p5_ai.py", label="AI 疫情助手（生成式 AI）", icon="🤖")

st.header("選一年來看")
year = st.selectbox("年份", sorted(df["年份"].unique(), reverse=True))
one_year = df[df["年份"] == year]
st.write(f"{year} 年臺南共有 **{one_year['確定病例數'].sum():,}** 例確定病例。")

st.header("資料長什麼樣子")
st.write(f"下面是 {year} 年的前 10 筆，一列是一筆確定病例。")
st.dataframe(one_year.head(10), hide_index=True)

st.header("資料來源")
st.write(
    "衛生福利部疾病管制署〈登革熱 1998 年起每日確定病例統計〉，"
    "政府資料開放授權條款第 1 版。"
)
st.write("資料集說明：https://data.gov.tw/dataset/21025")
st.write("下載網址：https://od.cdc.gov.tw/eic/Dengue_Daily.csv")
st.info("這裡只留下居住地在臺南市的病例和部分欄位，下載日期是 2026 年 12 月 1 日。")
