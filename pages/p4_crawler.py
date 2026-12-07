import io

import pandas as pd
import requests
import streamlit as st

URL = "https://od.cdc.gov.tw/eic/Dengue_Daily_last12m.csv"

st.title("🌐 最新疫情")
st.write("按下按鈕，程式會到疾病管制署的開放資料網站抓「近 12 個月」的全國病例。")
st.caption(f"資料網址：{URL}")


@st.cache_data(ttl=3600, show_spinner="正在向疾管署抓資料…")
def fetch():
    """抓一次之後記住一小時，不要每次操作都去打擾對方的網站。"""
    r = requests.get(URL, timeout=30, headers={"User-Agent": "school-python-course"})
    r.raise_for_status()
    data = pd.read_csv(io.BytesIO(r.content), encoding="utf-8-sig")
    return data, pd.Timestamp.now(tz="Asia/Taipei")


if st.button("抓取最新資料", type="primary"):
    st.session_state["want_data"] = True

if not st.session_state.get("want_data"):
    st.info("還沒抓資料。按上面的按鈕開始。")
    st.stop()

try:
    df, fetched_at = fetch()
except Exception as e:
    st.error(f"抓不到資料：{e}")
    st.stop()

df["發病日"] = pd.to_datetime(df["發病日"])
st.success(f"抓到 {len(df):,} 筆，抓取時間 {fetched_at:%Y-%m-%d %H:%M}。")

c1, c2, c3 = st.columns(3)
c1.metric("近 12 個月全國病例", f"{df['確定病例數'].sum():,} 例")
c2.metric("最新一筆的發病日", f"{df['發病日'].max():%Y-%m-%d}")
c3.metric("其中居住在臺南", f"{df[df['居住縣市'].isin(['台南市', '臺南市'])]['確定病例數'].sum():,} 例")

left, right = st.columns(2)
with left:
    st.subheader("各縣市病例數")
    by_city = df.groupby("居住縣市")["確定病例數"].sum().sort_values(ascending=False)
    st.bar_chart(by_city.head(10), horizontal=True)
with right:
    st.subheader("本土還是境外移入")
    st.bar_chart(df.groupby("是否境外移入")["確定病例數"].sum())
    st.subheader("境外移入最多的國家")
    st.dataframe(
        df[df["是否境外移入"] == "是"].groupby("感染國家")["確定病例數"].sum()
        .sort_values(ascending=False).head(5).reset_index(),
        hide_index=True,
    )

st.subheader("每月病例數")
monthly = df.groupby(df["發病日"].dt.strftime("%Y-%m"))["確定病例數"].sum()
st.line_chart(monthly, x_label="月份", y_label="病例數")

with st.expander("爬蟲的禮貌"):
    st.write(
        "這是政府公開、允許下載的資料。程式設定一小時內只抓一次，"
        "並設定等待上限 30 秒，避免對方網站負擔太重。"
    )
