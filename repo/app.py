import streamlit as st
import pandas as pd
import plotly.express as px
import time

st.title("📊 每月收支分析系統")
st.write("🔥 這是不知道改了第幾版")

# ===== 初始化資料 =====
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["月份", "收入", "支出", "結餘"])

# ===== 輸入區 =====
st.subheader("✏️ 輸入資料")

with st.form("input_form"):
    month = st.text_input("月份 (例如: 2026-04)")
    income = st.number_input("收入", min_value=0.0, step=1000.0)
    expense = st.number_input("支出", min_value=0.0, step=1000.0)

    submitted = st.form_submit_button("新增資料")

if submitted:
    if month.strip() == "":
        st.warning("⚠️ 請輸入月份")
    else:
        balance = income - expense

        new_row = pd.DataFrame({
            "月份": [month],
            "收入": [income],
            "支出": [expense],
            "結餘": [balance]
        })

        st.session_state.data = pd.concat(
            [st.session_state.data, new_row],
            ignore_index=True
        )

        st.success("資料已新增！")

# ===== 顯示資料 =====
st.subheader("📋 收支紀錄")

if not st.session_state.data.empty:
    df = st.session_state.data.copy()

    # 👉 排序用（但不影響顯示）
    df["排序"] = pd.to_datetime(df["月份"], errors="coerce")
    df = df.sort_values("排序")

    st.dataframe(df.drop(columns=["排序"]))
else:
    df = pd.DataFrame()
# ===== 打字動畫 =====
def typewriter(text):
    placeholder = st.empty()
    displayed = ""
    for char in text:
        displayed += char
        placeholder.markdown(displayed)
        time.sleep(0.1)    

# ===== 評價 =====
if not df.empty:
    latest_balance = df.iloc[-1]["結餘"]

    st.subheader("📢 本月評價")
    typewriter("正在分析你的財務狀況...")
     # 👉 進度條動畫
    progress = st.progress(0)
    for i in range(101):
        time.sleep(0.07)
        progress.progress(i)

    if latest_balance > 3000:
        st.success("這個月存了好多 干 好爽!")
    elif latest_balance > 1000 and latest_balance <= 3000:
        st.info("下個月可以多花一千")
    elif latest_balance > 0 and latest_balance <= 1000:
         st.info("有存有賺啦")
    elif latest_balance == 0:
        st.info("理財大師 ") 
    elif latest_balance > -1000:
        st.info("正常發揮 彩券行下個月就是銀行")          
    else:
        st.error("花錢是我的事，存錢就是錢包該思考的了")

# ===== 折線圖（完全修正版本）=====
if not df.empty:
    st.subheader("📈 結餘變化")

    plot_df = df.copy()

    # 👉 轉字串（避免被當數字）
    plot_df["月份"] = plot_df["月份"].astype(str)

    # 👉 固定順序（超關鍵）
    month_order = plot_df["月份"].tolist()

    fig = px.line(
        plot_df,
        x="月份",
        y="結餘",
        markers=True,
        title="每月結餘變化",
        category_orders={"月份": month_order}
    )

    # 👉 強制分類軸（雙保險）
    fig.update_xaxes(type="category")

    st.plotly_chart(fig, use_container_width=True)

# ===== 清空資料 =====
if st.button("🗑️ 點兩下清空所有資料"):
    st.session_state.data = pd.DataFrame(columns=["月份", "收入", "支出", "結餘"])
    st.success("已清空資料！")
    #python -m streamlit run app.py

