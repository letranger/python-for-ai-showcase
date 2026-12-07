import streamlit as st

st.set_page_config(page_title="臺南登革熱觀察站", page_icon="🦟", layout="wide")

pages = [
    st.Page("pages/home.py", title="首頁", icon="🏠", default=True),
    st.Page("pages/p1_numpy.py", title="疫情計算機", icon="🔢"),
    st.Page("pages/p2_pandas.py", title="病例查詢", icon="📋"),
    st.Page("pages/p3_charts.py", title="疫情圖表", icon="📊"),
    st.Page("pages/p4_crawler.py", title="最新疫情", icon="🌐"),
    st.Page("pages/p5_ai.py", title="AI 疫情助手", icon="🤖"),
]

st.navigation(pages).run()
