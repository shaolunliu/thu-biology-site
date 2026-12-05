# 東海大學生命科學系 系網（新版）

內容與版面分離的靜態網站：改 `data/` 的 JSON，執行 `python3 build.py`，就會在 `dist/` 產生整個網站。不需要資料庫、不需要後台，也不需要安裝任何套件。

## 上線方式（擇一）

**A. GitHub Pages（建議，免費且可自動部署）**
1. 在 GitHub 建一個 repo，把整個資料夾推上去。
2. repo 的 Settings → Pages → Source 選「GitHub Actions」。
3. 之後每次 push，`.github/workflows/deploy.yml` 會自動建置並上線。
4. 若要用 `biology.thu.edu.tw` 網域，請電算中心把 DNS 指到 GitHub Pages。

**B. 學校主機**
執行 `python3 build.py` 後，把 `dist/` 裡的所有檔案上傳到網站根目錄即可。

## 日後用 Claude 管理

把這個資料夾交給 Claude（Claude Code 連 GitHub repo，或在對話中上傳），直接說「新增一則公告：……」「張老師的專長改成……」即可。Claude 會依 `CLAUDE.md` 的說明修改資料、重新建置並推送。

## 論文自動更新

`update_publications.py` 每週一凌晨由 GitHub Actions 自動執行，從 ORCID／OpenAlex 抓各老師近 5 年的論文，更新個人頁、首頁「最新研究發表」與研究成果頁，並在 `publications_report.md` 列出本週新增項目。也可以手動執行 `python3 update_publications.py`。

## 上線後的 SEO 待辦

1. 保留 `biology.thu.edu.tw` 網域；學校主機請使用 `.htaccess` 的 301 轉址，GitHub Pages 則由 `404.html` 轉址。
2. 到 Google Search Console 驗證網域、提交 `sitemap.xml`。
3. 請學校首頁、理學院、各實驗室網站、系友會與社群連回系網。
4. 每月至少發布幾則消息或研究報導，讓網站持續有新內容。

## 資料夾結構

```
data/site.json      系所基本資料、首頁標語、快捷入口
data/people.json    專任教師、行政人員
data/news.json      公告、課務實習、專題演講、專題報導
data/pages.json     關於本系、課程、招生、研究成果、實習
assets/             樣式、互動程式、圖片與檔案
build.py            產生器
dist/               產出的網站（自動產生，不要手動改）
```
