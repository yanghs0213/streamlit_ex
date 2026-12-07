# https://console.cloud.google.com/bigquery
# 키 생성후 키 파일(*.json) 다운로드
# 프로젝트 폴더/
# ├── app.py
# └── .streamlit/
#     └── secrets.toml

# secrets.toml 파일
# gcp_service_account_json = '''
# 여기에 내려받은 JSON 파일의 전체 내용을 붙여넣기
# '''

# pip install streamlit google-cloud-bigquery db-dtypes


import json
import streamlit as st
import pandas as pd
from google.cloud import bigquery
from google.oauth2 import service_account

# Secrets에 붙여넣은 JSON 키로 접속
key = json.loads(st.secrets["gcp_service_account_json"])
credentials = service_account.Credentials.from_service_account_info(key)

client = bigquery.Client(
    project="k-move0",
    credentials=credentials
)

st.title('1. thelook_ecommerce.user 조회')

query = '''
    SELECT id, first_name, last_name, age, gender
    FROM `bigquery-public-data.thelook_ecommerce.users`
    ORDER BY id
    LIMIT 20
'''

df = client.query(query).to_dataframe()

st.caption('thelook_ecommerce.users')
st.dataframe(df, hide_index=True)

st.divider()
st.title('2. thelook_ecommerce 분석보고서')

# 완료된 주문 상품 조회
query = """
    SELECT
        DATE_TRUNC(DATE(oi.created_at), MONTH) AS order_month,
        oi.order_id,
        oi.sale_price,
        p.category
    FROM `bigquery-public-data.thelook_ecommerce.order_items` AS oi
    JOIN `bigquery-public-data.thelook_ecommerce.products` AS p
        ON oi.product_id = p.id
    WHERE oi.status = 'Complete'
"""

df = client.query(query).to_dataframe()

# 전체 매출과 완료 주문 수 계산
total_sales = df["sale_price"].sum()
total_orders = df["order_id"].nunique()
average_order = total_sales / total_orders

# 핵심 지표 표시
col1, col2, col3 = st.columns(3)

col1.metric("완료 주문 수", f"{total_orders:,}건")
col2.metric("완료 상품 매출", f"${total_sales:,.2f}")
col3.metric("주문당 평균 매출", f"${average_order:,.2f}")

# 월별 매출 차트
monthly_sales = (
    df.groupby("order_month", as_index=False)["sale_price"]
    .sum()
    .sort_values("order_month")
    .rename(columns={
        "order_month": "월",
        "sale_price": "매출액"
    })
)

st.subheader("월별 매출")
st.line_chart(monthly_sales, x="월", y="매출액")

# 카테고리별 매출 차트
category_sales = (
    df.groupby("category", as_index=False)["sale_price"]
    .sum()
    .sort_values("sale_price", ascending=False)
    .head(10)
    .rename(columns={
        "category": "카테고리",
        "sale_price": "매출액"
    })
)

st.subheader("매출 상위 10개 카테고리")
st.bar_chart(category_sales, x="카테고리", y="매출액")

# 조회 결과 미리 보기
st.subheader("데이터 미리보기")
st.dataframe(df.head(10), hide_index=True)