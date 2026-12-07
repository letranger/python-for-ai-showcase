import numpy as np
import streamlit as st

st.title("🔢 疫情計算機")
st.write("用 NumPy 陣列做計算：一個陣列裝一整年每一週的病例數。")

# 整份 CSV 讀成二維的文字陣列，再把要用的三欄切出來、轉成適合計算的型別
data = np.loadtxt("data/dengue_tainan.csv", delimiter=",", dtype=str, skiprows=1, encoding="utf-8")
dates = np.char.replace(data[:, 0], "/", "-").astype("datetime64[D]")  # 發病日
years = data[:, 1].astype(int)                                         # 年份
counts = data[:, -1].astype(int)                                       # 確定病例數

# 每一列是那一年的第幾天（1/1 是第 0 天），除以 7 就是第幾週（第 0 格是第 1 週）
day_of_year = (dates - dates.astype("datetime64[Y]")).astype(int)
week_index = day_of_year // 7

# ---------- 第一部分：真實資料 ----------
st.header("一年 53 週的病例數")
year = st.selectbox("年份", [2023, 2015, 2007, 2012, 2010, 2024, 2014])
this_year = years == year      # 布林陣列：哪幾列是這一年

# 把這一年的病例數裝進長度 53 的陣列：1/1～1/7 是第 1 週，放在第 0 格
cases = np.zeros(53, dtype=int)
np.add.at(cases, week_index[this_year], counts[this_year])

c1, c2, c3, c4 = st.columns(4)
c1.metric("全年合計 sum()", f"{cases.sum():,}")
c2.metric("單週最多 max()", f"{cases.max():,}")
c3.metric("最多的那一週 argmax()", f"第 {cases.argmax() + 1} 週")
c4.metric("每週平均 mean()", f"{cases.mean():.1f}")

window = st.slider("移動平均的週數", 1, 8, 3)
smooth = np.convolve(cases, np.ones(window) / window, mode="same")

s1, s2 = st.columns(2)
s1.metric(f"{window} 週移動平均的最大值 max()", f"{smooth.max():,.1f}")
s2.metric("平均後最多的那一週 argmax()", f"第 {smooth.argmax() + 1} 週")

with st.expander("看這兩個陣列"):
    left, right = st.columns(2)
    left.caption("每週病例數 cases")
    left.write(cases)
    right.caption(f"{window} 週移動平均 smooth")
    right.write(np.round(smooth, 1))

# ---------- 第二部分：模擬 ----------
st.header("如果每週都變成前一週的 r 倍")
st.write("疫情剛開始時，病例數常常是一週一週乘上去的。調整下面的數字，看幾週後會變多少。")

a, b, c = st.columns(3)
start = a.slider("第 1 週的病例數", 1, 50, 5)
rate = b.slider("每週變成幾倍 (r)", 0.5, 3.0, 1.5, step=0.1)
weeks = c.slider("模擬幾週", 4, 20, 10)

n = np.arange(weeks)            # 0, 1, 2, ...
sim = start * rate ** n         # 一行算出每一週，不用迴圈

st.write(f"第 {weeks} 週會有 **{sim[-1]:,.0f}** 例，這 {weeks} 週合計 **{sim.sum():,.0f}** 例。")
st.caption("每一週的模擬病例數 sim（第 0 格是第 1 週）")
st.write(np.round(sim).astype(int))
