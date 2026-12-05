"""台灣產業營業額分析前端"""

import os

import pandas as pd
import requests
import streamlit as st

# 後端 API 位址
BACKEND_URL = os.getenv("BACKEND_URL")

# 網頁設定
st.set_page_config(
    page_title="台灣產業營業額分析",
    layout="wide",
)

# 檢查環境變數
if not BACKEND_URL:
    st.error("尚未設定 BACKEND_URL 環境變數")
    st.stop()

st.title("台灣產業營業額分析")
st.write("批發、零售及餐飲業統計 Dashboard")

# 說明輸入資料及分析結果
st.info(
    "請上傳經濟部批發、零售及餐飲業營業額 CSV 資料。"
    "系統提供敘述統計、營業額時間趨勢及各行業營業額比較，"
    "協助使用者了解產業發展情形。"
)

# 更換檔案時清除舊結果
def clear_result():
    st.session_state.pop("result", None)


uploaded_file = st.file_uploader(
    "請上傳 CSV 檔案",
    type=["csv"],
    on_change=clear_result,
)

# 呼叫後端 API
if uploaded_file is not None:
    if st.button("執行統計分析"):
        clear_result()

        try:
            with st.spinner("正在進行統計分析..."):
                response = requests.post(
                    f"{BACKEND_URL}/predict",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "text/csv",
                        )
                    },
                    timeout=120,
                )

            if response.status_code == 200:
                st.session_state["result"] = response.json()
            else:
                st.error(f"分析失敗：{response.text}")

        except requests.RequestException as error:
            st.error(f"後端連線失敗：{error}")

# 顯示分析結果
if "result" in st.session_state:
    result = st.session_state["result"]

    industries = {
        item["industry"]: item
        for item in result["results"]
    }

    st.success("分析成功")
    st.metric("分析行業數", len(industries))

    tab1, tab2, tab3 = st.tabs(
        ["敘述統計", "時間趨勢", "行業比較"]
    )

    # 1. 敘述統計
    with tab1:
        industry = st.selectbox(
            "選擇行業",
            list(industries),
            key="stats_industry",
        )

        stats = industries[industry]["statistics"]

        labels = {
            "count": "資料筆數",
            "mean": "平均數",
            "std": "標準差",
            "min": "最小值",
            "25%": "第一四分位數",
            "50%": "中位數",
            "75%": "第三四分位數",
            "max": "最大值",
        }

        stats_df = pd.DataFrame(
            stats.items(),
            columns=["統計量", "數值"],
        )

        stats_df["統計量"] = stats_df["統計量"].map(labels)
        stats_df["數值"] = stats_df["數值"].round(2)

        st.subheader("敘述統計量")
        st.dataframe(stats_df, hide_index=True)
        st.caption("營業額單位：億元（資料筆數除外）")

    # 2. 時間趨勢分析
    with tab2:
        industry = st.selectbox(
            "選擇行業",
            list(industries),
            key="trend_industry",
        )

        trend = pd.DataFrame(
            industries[industry]["trend"]
        )

        trend["date"] = pd.to_datetime(trend["date"])
        trend = trend.set_index("date")

        trend = trend.rename(columns={
            "revenue": "月營業額",
            "ma12": "12個月移動平均",
            "yoy": "年成長率",
        })

        st.subheader("月營業額與移動平均（億元）")
        st.line_chart(
            trend[["月營業額", "12個月移動平均"]]
        )

        st.subheader("年成長率（%）")
        st.line_chart(trend["年成長率"])

        st.dataframe(trend)

    # 3. 行業比較分析
    with tab3:
        comparisons = result["comparisons"]

        month = st.selectbox(
            "選擇月份",
            sorted(comparisons, reverse=True),
        )

        comparison = pd.DataFrame(comparisons[month])

        selected = st.multiselect(
            "選擇比較行業",
            comparison["industry"].tolist(),
            default=comparison["industry"].head(5).tolist(),
        )

        comparison = comparison[
            comparison["industry"].isin(selected)
        ]

        comparison = comparison.rename(columns={
            "industry": "行業",
            "revenue": "營業額",
        })

        st.subheader("各行業營業額比較（億元）")

        if comparison.empty:
            st.info("請至少選擇一個行業")
        else:
            st.bar_chart(
                comparison,
                x="行業",
                y="營業額",
            )

            st.dataframe(comparison, hide_index=True)