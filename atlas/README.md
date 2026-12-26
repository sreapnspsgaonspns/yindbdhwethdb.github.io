# Personal Agent Atlas 數據鏡像（路線 A）

公開頁：https://yindbdhwethdb.github.io/atlas/

## 授權與署名

- `data/atlas.json` 來自 [Personal Agent Atlas](https://www.personalagentatlas.com)，依 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權使用，署名「Personal Agent Atlas」。
- 本目錄的文字與設計為鏡像方自建；不複製原站文案、版式或 logo。與原站無隸屬關係。
- 補位層（台灣／香港／中國大陸地區、五家免費層）為鏡像方查核，日期標在頁面上。

## 同步

GitHub Actions 每週抓取原站 `atlas.json`，驗證 license 欄位後比對 hash；有變化才提交，提交訊息帶數據的 `checked` 日期。歷史版本即 git 歷史。

## 結構

- `index.html` — 自建呈現層（總表、篩選、補位層）
- `data/atlas.json` — 鏡像數據（CC BY 4.0）
- `sync-atlas.py` — 同步腳本（Actions 與本地共用）
