# IC載板業務戰略情報系統 V3.0

## 部署
1. 建立 GitHub 公開 repository（建議新建，不覆蓋舊版）。
2. 將本壓縮檔內容（包括隱藏資料夾 `.github/workflows/`）全部上傳至 repository 根目錄。
3. Settings → Pages → Deploy from a branch → `main` / `(root)` → Save。
4. Actions → Update public news → Run workflow，第一次手動執行以產生新聞資料。
5. Settings → Actions → General → Workflow permissions 設為 Read and write permissions，讓工作流程可以提交 `data/news.json`。若組織政策不允許，請改用有適當授權的部署方式。
6. 之後預設每天台灣時間07:17左右觸發，GitHub 排程可能延遲或略過；可手動執行。

## 設計說明
- 產業情報是**重新實作的原生分頁**，並非從原網站複製其原始碼。採 Google News 公開 RSS 搜尋結果；搜尋來源和分類規則可於 `update_news.py` 修改。可能因來源變動、網路限制而失敗；保留上次成功資料。
- 決策關係圖是**重新實作的原生分頁**，含多客戶代碼、職稱節點、拖曳、連線、PNG、JSON備份。舊站 localStorage 資料不會自動搬移。
- 新聞到商機是半自動：自動擷取、關鍵字分類及提示，使用者確認後按「轉為商機候選」，再手動評分及建立行動。**沒有接入生成式 AI API**。
- Design-in 管理完全不在此專案內。
- GitHub Pages 是公開網站，**不可放入機密資料**。本機 localStorage 無加密、無跨裝置同步，使用客戶代碼及職稱。
- PNG 為原生 Canvas 繪製節點與線條；部分長文字可能被截斷。

## 檔案
- `index.html` UI
- `app.js` 分頁、關係圖、商機評分、行動中心
- `update_news.py` RSS擷取與規則分類
- `data/news.json` 公開新聞快取
- `.github/workflows/update-news.yml` 每日自動化
