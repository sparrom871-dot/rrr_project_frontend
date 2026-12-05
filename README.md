# Taiwan Industry Revenue Dashboard

台灣批發、零售及餐飲業營業額分析系統的前端介面，使用 Streamlit 建立互動式 Dashboard，透過 FastAPI 取得後端統計分析結果。

## Features

- CSV 檔案上傳
- 敘述統計分析
- 月營業額時間趨勢
- 12 個月移動平均
- 年成長率分析
- 不同行業營業額比較
- 輸入資料與 API 連線錯誤提示

## Architecture

Frontend 負責使用者介面、API 請求及結果視覺化；所有統計計算均由 Backend Python Package 執行。

```text
CSV → Streamlit → FastAPI → Python Package
         ↑                      │
         └──── JSON Results ────┘
```

## Requirements

- Python 3.12
- Streamlit
- Requests
- Pandas
- Docker

## Local Development

建立虛擬環境並安裝相依套件：

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

確認後端 API 已啟動，再設定環境變數並執行前端：

```bash
export BACKEND_URL=http://127.0.0.1:8000
python -m streamlit run app.py --server.headless true
```

開啟 http://localhost:8501。

## Environment Variables

| Variable | Description |
|---|---|
| BACKEND_URL | Backend API address |

本機開發使用 `http://127.0.0.1:8000`，Docker Compose 環境使用 `http://backend:8000`。

可參考 `.env.example` 設定環境變數。

## Docker

建立前端 Docker Image：

```bash
docker build -t rrr_project_frontend:dev .
```

完整前後端系統請使用 Backend Repository 中的 Docker Compose：

```bash
docker compose up --build
```

## Usage

1. 開啟 Streamlit 網頁。
2. 上傳經濟部批發、零售及餐飲業營業額 CSV。
3. 點擊「執行統計分析」。
4. 切換敘述統計、時間趨勢及行業比較分頁。
5. 選擇欲分析的行業與月份。

## CI/CD

GitHub Actions 自動建置 Docker Image 並檢查 Streamlit 服務是否正常啟動。推送版本 Tag 後，自動發布對應版本至 Docker Hub。

## Repository Links

- [Backend GitHub](https://github.com/sparrom871-dot/rrr_project)
- [Frontend GitHub](https://github.com/sparrom871-dot/rrr_project_frontend)
- [Backend Docker Hub](https://hub.docker.com/r/sparrom871/rrr_project)
- [Frontend Docker Hub](https://hub.docker.com/r/sparrom871/rrr_project_frontend)