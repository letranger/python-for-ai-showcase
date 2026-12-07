# 臺南登革熱觀察站（完整成果示範版）

「Python for AI」學期初給學生看的成品：首頁加五個主題頁，是學期結束時網站可能的樣子。

| 頁面 | 檔案 | 對應主題 |
|---|---|---|
| 首頁 | `pages/home.py` | 選題與發佈 |
| 疫情計算機 | `pages/p1_numpy.py` | NumPy |
| 病例查詢 | `pages/p2_pandas.py` | Pandas |
| 疫情圖表 | `pages/p3_charts.py` | Matplotlib |
| 最新疫情 | `pages/p4_crawler.py` | 網路爬蟲 |
| AI 疫情助手 | `pages/p5_ai.py` | 生成式 AI |

## 資料

衛生福利部疾病管制署〈登革熱 1998 年起每日確定病例統計〉（<https://data.gov.tw/dataset/21025>），政府資料開放授權條款第 1 版。`data/dengue_tainan.csv` 只留居住地在臺南市的病例與部分欄位，下載日期 2026-12-01。

## 執行

```
pip install -r requirements.txt
streamlit run app.py
```

## AI 疫情助手的設定

在 `.streamlit/secrets.toml`（本機）或 Community Cloud 的 Secrets 設定 OpenAI 相容的語言模型：

```
LLM_BASE_URL = "http://主機:埠號/v1"
LLM_MODEL = "模型名稱"
LLM_API_KEY = "需要金鑰時才填"
```

沒有設定時，這一頁只顯示整理好的統計資料和提示訊息。

## 其他

- `packages.txt` 讓 Streamlit Community Cloud 安裝中文字型，圖表的中文字才不會變成方塊。
