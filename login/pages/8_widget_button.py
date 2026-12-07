import streamlit as st
import numpy as np
import pandas as pd

st.title('1. Button 실습')

# 버튼 생성
st.button('버턴')

# 버튼 클릭 이벤트 
button1 = st.button('HELLO 경고창')

if button1:
    st.toast('안녕하세요')

# 버튼 클릭 여부 확인
button2 = st.button('버튼 클릭 여부 확인')

# API 설명
# st.button() : 버튼 생성
# 반환값 : True 또는 False
# 버튼을 클릭하면 True가 반환된다.
# 클릭하지 않은 상태에서는 False가 반환된다.
# st.toast() 팝업창 생성

if button2:
    st.write('버튼이 눌렸습니다!')
else:
    st.write('버튼을 기다리고 있습니다.')



# 버턴을 이용한 계산
st.title('2. 버튼으로 계산하기')

# 버튼 클릭
if st.button('합계 계산 100 + 200 + 300 ?'):
    # 계산
    result = 100 + 200 + 300
    # 결과 출력
    st.write(f'계산 결과: {result}')

# 버턴으로 데이터 생성
st.title('3. 난수 생성 프로그램')
if st.button('난수 생성'):
    # 1~100 사이의 난수 5개 생성
    numbers = np.random.randint(1, 101, size=5)
    st.write('생성된 난수:', numbers)
    st.caption(type(numbers))



# DataFrame을 CSV로 다운로드
st.title('CSV 다운로드')
# DataFrame 생성
df = pd.DataFrame({
    'name': ['Kim', 'Lee', 'Park'],
    'age': [25, 30, 28],
    'score': [90, 85, 95]
})

st.dataframe(df)

# to_csv() : DataFrame을 CSV 문자열로 변환한다.
df_csv = df.to_csv(index=False)

# CSV 다운로드 버튼
st.download_button(
    label='CSV파일로 다운로드',
    data= df_csv,
    file_name='sample.csv',
    mime='text/csv'
)
# 매개변수	설명
# label	버튼에 표시할 이름
# data	다운로드할 데이터
# file_name	저장할 파일명
# mime	파일의 MIME 타입