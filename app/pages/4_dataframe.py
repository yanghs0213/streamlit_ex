import streamlit as st
import pandas as pd

st.title('1. DataFrame 출력')

# DataFrame 생성
df = pd.DataFrame({
    '상품명': ['노트북', '마우스', '키보드', '모니터'],
    '가격': [1500000, 30000, 80000, 350000],
    '판매량': [10, 50, 30, 20]
})

# DataFrame 출력 - 기본값
st.dataframe(df)

# 컨테이너 너비에 맞춰 출력
st.dataframe(df, use_container_width=True)

# 지정한 너비로 출력
st.dataframe(df, width=500)

# 인덱스 숨기기
st.subheader('인덱스 숨기기')
st.dataframe(df, hide_index=True)

# 컬럼별 데이터 형식 지정
st.title('DataFrame 컬럼별 데이터 형식 지정')

st.dataframe(
    df,
    hide_index=True,
    column_config={
        '상품명': '상품 이름',
        '가격': st.column_config.NumberColumn(
            '판매 가격',
            format='%d 원'
        ),
        '판매량': st.column_config.NumberColumn(
            '판매 수량',
            format='%d 개'
        )
    }
)

# 정적 테이블
# st.table()은 DataFrame을 정적인 표 형태로 출력하는 함수이다.
# st.dataframe()과 달리 사용자가 표의 데이터를 탐색하거나 정렬하는 인터랙티브 기능을 제공하지 않는다.

st.title('Static Table 실습')

df_static = pd.DataFrame({
    '이름': ['Kim', 'Lee', 'Park'],
    '나이': [25, 30, 28],
    '점수': [90, 85, 95]
})

# 정적인 표 출력
st.table(df_static)

st.title('st.dataframe() vs st.table()')
# markdown 표는 정적 표
st.markdown('''
| 구분 | `st.dataframe()` | `st.table()` |
|---|---|---|
|    출력 형태   |   인터랙티브 표    |    정적 표   |
|    정렬   |   지원    |    미지원   |
|    데이터 탐색   |   지원    |    제한적   |
|    화면 크기   |   스크롤 가능    |    데이터 전체 표시   |
|    활용   |   대량 데이터 탐색    |    간단한 결과 요약   |
''')