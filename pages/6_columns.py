import streamlit as st

st.title('Columns 실습')
# st.columns()는 웹 화면을 여러 개의 세로 영역으로 분할하는 레이아웃 함수이다.


# 화면을 3개의 컬럼으로 분할
col1, col2, col3 = st.columns(3)

# 첫 번째 컬럼
col1.metric(
    label='달러 USD',
    value='1,228원',
    delta='-12원'
)

# 두 번째 컬럼
col2.metric(
    label='일본 JPY',
    value='958원',
    delta='-7원'
)

# 세 번째 컬럼
col3.metric(
    label='유럽 EUR',
    value='1,335원',
    delta='11원'
)


st.title('컬럼 너비 조정')
# st.columns(3) : 동일한 너비의 3개 컬럼
# st.columns([2, 1]) : 2:1 비율의 컬럼
# with col1: : 특정 컬럼 영역에 출력 요소 배치

# 첫 번째 컬럼은 2, 두 번째는 1의 비율
col1, col2 = st.columns([2, 1])

with col1:
    st.header('주요 분석')
    st.write('매출 데이터 분석 결과')

with col2:
    st.header('요약')
    st.metric('총매출', '1,500만 원')