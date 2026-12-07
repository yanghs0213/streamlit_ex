import streamlit as st
import pandas as pd

# st.metric()은 핵심 성과 지표(KPI)를 카드 형태로 출력하는 함수이다.
# 데이터 분석 대시보드에서 매출액, 방문자 수, 판매량, 주가, 온도 등의 주요 수치를 표현할 때 사용한다.

st.title('Metric 실습')

# 온도
st.metric(
    label='온도',
    value='10°C',
    delta='1.2°C'
)

# 주식 가격
st.metric(
    label='삼성전자',
    value='61,000 원',
    delta='-1,200 원'
)

# 매개변수	설명
# label	지표 이름
# value	현재 지표 값
# delta	이전 값과의 변화량
# delta_color	변화량의 색상 표현 방식
# help	추가 설명 및 도움말

import streamlit as st

st.title('Metric 변화량')

# 증가
st.metric(
    label='매출액',
    value='1,500만 원',
    delta='200만 원'
)


st.title('양수와 음수 변화량')

# 감소
st.metric(
    label='방문자 수',
    value='1,200명',
    delta='-300명'
)

# 변화 없음
st.metric(
    label='재고 수량',
    value='500개',
    delta='0개'
)


st.title('Delta Color 옵션')
# 옵션	설명
# normal	양수는 초록색, 음수는 빨간색
# inverse	양수는 빨간색, 음수는 초록색
# off	변화량의 색상 강조를 비활성화

# 기본 방식
st.metric(
    '매출액',
    '1,500만 원',
    '200만 원',
    delta_color='normal'
)

# 증가를 좋지 않은 변화로 표시
st.metric(
    '불량률',
    '5%',
    '2%',
    delta_color='inverse'
)

# 변화량을 회색으로 표시
st.metric(
    '방문자 수',
    '1,200명',
    '100명',
    delta_color='off'
)


# st.metric()이 단순히 숫자를 출력하는 함수가 아니라 실제 분석 결과를 표현하는 도구

st.title('ex) 매출 분석 KPI')

# 월별 매출 데이터
df = pd.DataFrame({
    '월': ['1월', '2월', '3월', '4월'],
    '매출': [1000, 1200, 1500, 1800]
})

# 최근 매출
current = df['매출'].iloc[-1]

# 이전 매출
previous = df['매출'].iloc[-2]

# 매출 증감액
delta = current - previous

# Metric 출력
st.metric(
    label='4월 매출액',
    value=f'{current:,}만 원',
    delta=f'{delta:+,}만 원'
)

st.dataframe(df, hide_index=True)