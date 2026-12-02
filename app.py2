# pages는 Streamlit이 멀티페이지 앱을 자동으로 구성하기 위해 정해둔 공식 폴더명
# pages 폴더 아래 파일로 이동하는 메뉴네비게이션을 자동으로 생성(페이지 왼쪽)
# 1. pages 폴더 생성
# 2. pages 폴더 아래 페이지가 될 파일 생성
#       1_text_elements.py 페이지 파일 생성
#       2_text_markdown.py 페이지 파일 생성
# 위치: streamlit run으로 실행하는 메인 파일(엔트리 포인트)과 같은 폴더 위치에 있어야 합니다.
# 자동 메뉴 생성: pages/ 안에 .py 파일을 넣어두면 별도 설정 없이도 Streamlit이 자동으로 인식해 사이드바 메뉴와 페이지 이동(st.switch_page) 대상으로 등록합니다.

import streamlit as st

# st.title()은 화면의 대표 제목을 표현한다.
st.title('app.py')

# st.text()	일반 문자열 출력
content = '''
    app.py는 Streamlit 앱의 시작점(엔트리 포인트)
    streamlit run app.py로 앱을 실행하는 출발점
    pages폴더아래 .py 페이지를 묶어 메뉴와 이동 경로를 관리
    Streamlit Cloud에 배포할 때 기본으로 찾아 실행하는 메인 파일
'''
st.text(content)

st.title('API 설명')

st.markdown('''
| 함수 | 기능 | 활용 목적 |
|---|---|---|
| `st.title()` | 큰 제목 | 페이지 제목 |
| `st.header()` | 제목 | 영역 구분 |
| `st.subheader()` | 하위 제목 | 세부 영역 |
| `st.caption()` | 작은 글씨 | 부가 설명 |
| `st.text()` | 일반 텍스트 | 문자열 출력 |
| `st.write()` | 다양한 자료형 | 범용 출력 |
| `st.markdown()` | Markdown | 문서 구성 |
| `st.code()` | 코드 블록 | 소스 코드 출력 |
| `st.latex()` | 수학 수식 | 공식 표현 |
| `st.divider()` | 구분선 | 콘텐츠 영역 구분 |
| `st.dataframe()` |	인터랙티브 표 |	데이터 탐색
| `st.table()` |	정적 표 |	데이터 요약
| `st.metric()` |	핵심 지표 카드 |	KPI 표현
| `st.columns()` |	컬럼 분할 |	화면 레이아웃
''')

st.subheader('Input Widgets 함수별 핵심 정리')

st.markdown('''
| 함수 | 기능 | 반환값 |
|---|---|---|
| `st.button()` | 버튼 클릭 | `bool` |
| `st.download_button()` | 파일 다운로드 | `bool` |
| `st.checkbox()` | 체크 여부 | `bool` |
| `st.radio()` | 하나의 항목 선택 | 선택값 |
| `st.selectbox()` | 드롭다운 선택 | 선택값 |
| `st.multiselect()` | 여러 항목 선택 | `list` |
| `st.slider()` | 숫자 및 범위 선택 | `int`, `float`, `tuple` 등 |
| `st.text_input()` | 문자열 입력 | `str` |
| `st.number_input()` | 숫자 입력 | `int`, `float` |
| `st.date_input()` | 날짜 입력 | `date` 등 |
''')