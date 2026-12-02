import streamlit as st
import pandas as pd

st.title('2_text_markdown.py')
st.text('Markdown은 별도의 HTML 태그 없이 간단한 기호를 이용하여 텍스트의 형태를 변경하는 문법이다.')


st.title('1. 제목과 글자 강조')

# API 설명
# st.markdown()	- Markdown문서 구성

# Markdown 제목
st.markdown('# 제목 1')
st.markdown('## 제목 2')
st.markdown('### 제목 3')

# 글자 굵게
st.markdown('**빅데이터 분석**')

# 기울임
st.markdown('*머신러닝 분석*')

# 취소선
st.markdown('~~기존 분석 결과~~')

# 인라인 코드(백틱 사용)
st.markdown('파이썬 함수는 `print()`이다.')

st.title('2. 목록 만들기')

# 순서가 없는 목록
st.markdown("""
- 데이터 수집
- 데이터 전처리
- 데이터 탐색
- 머신러닝 모델링
""")

# 순서가 있는 목록
st.markdown("""
1. 데이터 수집
2. 데이터 전처리
3. 데이터 분석
4. 모델 평가
""")


st.title('3. 색상과 이모티콘')

# 색상 적용
st.markdown(':green[초록색 텍스트]')
st.markdown(':blue[파란색 텍스트]')
st.markdown(':red[빨간색 텍스트]')

# 굵게 + 색상
st.markdown('**:blue[빅데이터 분석]**')

# 이모티콘
# 이모티콘은 아래의 Streamlit에서 지원하는 Emoji Shortcodes를 사용한다.
# https://streamlit-emoji-shortcodes-streamlit-app-gwckff.streamlit.app/
st.markdown('데이터 분석 :bar_chart:')
st.markdown('머신러닝 :robot:')
st.markdown('합격 :partying:')


st.title('4. 인용문과 구분선')

# 인용문( '>'를 사용)
st.markdown('''
>데이터는 새로운 시대의 자산이다.
>데이터를 분석하면 새로운 가치를 발견할 수 있다.
''')

# 구분선
st.divider()

# 마크다운 구분선
st.markdown('---')

st.text('다음 내용...')


st.title('5. Markdown 표 출력')

st.markdown('''
| 알고리즘 | 학습 유형 | 활용 분야 |
|:---|:---:|---:|
| LinearRegression | 지도학습 | 회귀 |
| LogisticRegression | 지도학습 | 분류 |
| KMeans | 비지도학습 | 군집화 |
''')


st.title('6. 외부 사이트 연결(링크)')
st.markdown(
    '[Streamlit 공식 홈페이지](https://streamlit.io)'
)
st.markdown(
    '[Streamlit 문서](https://docs.streamlit.io)'
)

# html()함수를 사용하여 html문법을 사용가능하다.
st.html('<a href="http://www.naver.com">네이버</>')