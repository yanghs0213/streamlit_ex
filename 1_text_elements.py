import streamlit as st
import pandas as pd

# 제목 텍스트 출력
# st.title()은 화면의 대표 제목을 표현한다.
# st.header()는 큰 영역을 구분할 때 사용한다.
# st.subheader()는 Header보다 작은 하위 제목을 표현한다.
# 문서의 목차를 구성하듯 계층적으로 사용하면 된다.
st.title('1_text_elements.py')
st.header('1. 데이터 분석')
st.subheader('1-1. 데이터 수집')


# 일반 텍스트 출력
# st.text()	일반 문자열 출력
# st.write()	다양한 자료형 출력. 료형에 따라 적절한 출력 형태를 선택한다.
# st.caption()	작은 글씨의 보조 설명



st.title('st.write() 활용')

# 문자열 출력
st.write('빅데이터 분석')

# 숫자 출력
st.write(100)

# 리스트 출력
st.write([10, 20, 30, 40])

# 딕셔너리 출력
st.write({
    'name': '홍길동',
    'age': 25,
    'job': 'Data Analyst'
})

# DataFrame 출력
df = pd.DataFrame({
    'name': ['Kim', 'Lee', 'Park'],
    'score': [90, 85, 95]
})

st.write(df)