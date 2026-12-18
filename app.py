import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="简单数据分析", layout="wide")
st.title("📊 Python 数据分析演示")

st.subheader("上传 CSV 进行可视化")
upload_file = st.file_uploader("上传数据文件（csv）", type="csv")

if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.dataframe(df, use_container_width=True)

    st.subheader("数据基本信息")
    st.write(df.describe())

    col1, col2 = st.columns(2)
    with col1:
        x_col = st.selectbox("X 轴", df.columns)
    with col2:
        y_col = st.selectbox("Y 轴", df.columns)

    fig = px.scatter(df, x=x_col, y=y_col)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("请上传 csv 文件查看分析图表")
