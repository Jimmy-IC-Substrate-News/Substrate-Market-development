# IC載板業務戰略情報系統 V3.4

- 首頁 index.html，互動 app.js，完整版決策圖 decision-map.html。
- 新聞 data/news.json 目前預載80則歷史新聞，V3.0原本空白的資料已替換。
- GitHub Actions：.github/workflows/update-news.yml，執行 update_news.py，直接更新 data/news.json。
- 每日07:17台灣時間排程（GitHub Actions可能延遲），也可手動Run workflow。
- 已移除先前另一套新聞更新workflow，避免互相覆寫。
- GitHub Pages選main/root，Actions需contents write權限。
- Design-in不納入。不要在公開網站或本機資料中存放機密客戶資訊。
- 完整決策圖與V3簡易圖資料不互通。
