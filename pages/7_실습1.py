import streamlit as st
import pandas as pd
import numpy as np

# ==========================================
# 1. 페이지 제목
# ==========================================

st.title('월별 매출 분석 대시보드')
st.caption('Streamlit Data Elements 종합 실습')

# divider() : 구분선
st.divider()  # 마크다운으로도 가능 st.markdown('---')


# ==========================================
# 2. 분석 데이터 생성
# ==========================================

# 월별 매출 데이터 생성
df = pd.DataFrame({
    '월': ['1월', '2월', '3월', '4월', '5월', '6월'],
    '노트북': [100, 120, 150, 130, 180, 200],
    '모니터': [80, 90, 100, 110, 120, 140],
    '키보드': [50, 60, 70, 80, 90, 100]
})

# 총매출 계산
df['총매출'] = df[['노트북', '모니터', '키보드']].sum(axis=1)

# 총매출 합계
total_sales = df['총매출'].sum()

# 월평균 매출
avg_sales = df['총매출'].mean()

# 최근 월 매출
current_sales = df['총매출'].iloc[-1]

# 이전 월 매출
previous_sales = df['총매출'].iloc[-2]

# 전월 대비 증감액
delta_sales = current_sales - previous_sales


# ==========================================
# 3. 핵심 지표 출력
# ==========================================

st.header('1. 핵심 매출 지표')

# 3개의 컬럼 생성
col1, col2, col3 = st.columns(3)

# 첫 번째 지표
col1.metric(
    label='총매출',
    value=f'{total_sales:,}만 원'
)

# 두 번째 지표
col2.metric(
    label='월평균 매출',
    value=f'{avg_sales:,.1f}만 원'
)

# 세 번째 지표
col3.metric(
    label='6월 매출',
    value=f'{current_sales:,}만 원',
    delta=f'{delta_sales:+,}만 원'
)


# ==========================================
# 4. 월별 매출 DataFrame
# ==========================================

st.divider()

st.header('2. 월별 매출 데이터')

# 인터랙티브 DataFrame
st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 5. 상품별 매출 요약
# ==========================================

st.divider()

st.header('3. 상품별 매출 요약')

# 상품별 매출 합계 계산
product_sales = pd.DataFrame({
    '상품명': ['노트북', '모니터', '키보드'],
    '총매출': [
        df['노트북'].sum(),
        df['모니터'].sum(),
        df['키보드'].sum()
    ]
})

# 정적인 테이블 출력
st.table(product_sales)


# ==========================================
# 6. 분석 결과 출력
# ==========================================

st.divider()

st.header('4. 분석 결과')

st.write(
    f'전체 매출은 {total_sales:,}만 원이다.'
)

st.write(
    f'월평균 매출은 {avg_sales:,.1f}만 원이다.'
)

st.write(
    f'6월 매출은 전월 대비 {delta_sales:+,}만 원 변화하였다.'
)

st.caption('본 데이터는 Streamlit 실습을 위한 가상 데이터이다.')