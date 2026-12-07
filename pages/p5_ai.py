import pandas as pd
import requests
import streamlit as st

st.title("🤖 AI 疫情助手")
st.write("先用 Pandas 把某一年的數字整理好，再交給語言模型用白話說明。")
st.info("這一頁用的是校內的語言模型，只能在校內網路使用；在家或用行動網路時按鈕會失敗。")

df = pd.read_csv("data/dengue_tainan.csv")
df["月"] = pd.to_datetime(df["發病日"]).dt.month

year = st.selectbox("要問哪一年", sorted(df["年份"].unique(), reverse=True), index=3)
one = df[df["年份"] == year]

# ---------- 交給 AI 的資料：只給統計結果，不給逐筆病例 ----------
facts = f"""{year} 年臺南市登革熱確定病例統計（資料來源：疾病管制署）
全年合計：{one['確定病例數'].sum()} 例
本土／境外移入：{one.groupby('是否境外移入')['確定病例數'].sum().to_dict()}
各月病例數：{one.groupby('月')['確定病例數'].sum().to_dict()}
病例最多的五個行政區：{one.groupby('行政區')['確定病例數'].sum().sort_values(ascending=False).head(5).to_dict()}
各年齡層病例數：{one.groupby('年齡層')['確定病例數'].sum().sort_values(ascending=False).head(6).to_dict()}
血清型：{one.groupby('血清型')['確定病例數'].sum().to_dict()}"""

with st.expander("交給 AI 的資料"):
    st.code(facts)

question = st.text_input("想問什麼", "用三句話說明這一年的疫情，並給高中生一個防蚊建議。")

# ---------- 金鑰放在 Streamlit 的 Secrets，不寫在程式裡 ----------
try:
    secrets = dict(st.secrets)
except Exception:      # 完全沒有 Secrets 檔案時
    secrets = {}

if "LLM_BASE_URL" not in secrets or "LLM_MODEL" not in secrets:
    st.warning(
        "這個網站還沒有設定語言模型。"
        "要啟用，請在 Secrets 裡設定 LLM_BASE_URL、LLM_MODEL，需要金鑰時再加 LLM_API_KEY。"
    )
    st.stop()

if st.button("問 AI", type="primary"):
    headers = {"Content-Type": "application/json"}
    if "LLM_API_KEY" in secrets:
        headers["Authorization"] = f"Bearer {secrets['LLM_API_KEY']}"
    body = {
        "model": secrets["LLM_MODEL"],
        "messages": [
            {"role": "system", "content": "你是公共衛生解說員，用繁體中文回答，只能根據使用者提供的統計數字，不要編造數字。"},
            {"role": "user", "content": f"{facts}\n\n問題：{question}"},
        ],
    }
    try:
        with st.spinner("AI 思考中…"):
            r = requests.post(
                secrets["LLM_BASE_URL"].rstrip("/") + "/chat/completions",
                headers=headers, json=body, timeout=120,
            )
            r.raise_for_status()
        st.write(r.json()["choices"][0]["message"]["content"])
        st.caption("AI 的回答可能有錯，數字請以上面「交給 AI 的資料」為準。")
    except Exception as e:
        st.error(f"呼叫語言模型失敗：{e}")
