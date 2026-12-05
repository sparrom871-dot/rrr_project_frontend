"""台灣產業營業額分析前端"""

import streamlit as st

# 網頁基本設定
st.set_page_config(
    page_title="台灣產業營業額分析",
    layout="wide",
)

st.title("台灣產業營業額分析")
st.write("批發、零售及餐飲業統計 Dashboard")

# CSV 上傳介面
uploaded_file = st.file_uploader(
    "請上傳 CSV 檔案",
    type=["csv"],
)

# 確認檔案上傳成功
if uploaded_file is not None:
    st.success(f"已上傳：{uploaded_file.name}")