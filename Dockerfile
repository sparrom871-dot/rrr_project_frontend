FROM python:3.12-slim

# 設定工作目錄
WORKDIR /app

# 安裝相依套件
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 複製前端程式
COPY app.py .

# 前端服務使用的 Port
EXPOSE 8501

# 啟動 Streamlit
ENTRYPOINT ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]