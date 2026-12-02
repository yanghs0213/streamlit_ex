<<<<<<< HEAD
import pandas as pd
import streamlit as st

st.title("첫 번째 Streamlit 앱")
st.write("Pandas DataFrame 샘플 데이터와 간단한 차트 예제입니다.")

# 1. 샘플 데이터프레임 생성
data = {
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "매출액(만원)": [120, 150, 180, 160, 210],
    "방문자수": [400, 480, 520, 490, 630],
}
df = pd.DataFrame(data)

# 2. 데이터프레임 출력
st.subheader("샘플 데이터프레임")
st.dataframe(df, use_container_width=True)

# 3. 간단한 차트 출력 (x축을 '월'로 지정)
st.subheader("월별 매출액 차트")
=======
import pandas as pd
import streamlit as st

st.title("첫 번째 Streamlit 앱")
st.write("Pandas DataFrame 샘플 데이터와 간단한 차트 예제입니다.")

# 1. 샘플 데이터프레임 생성
data = {
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "매출액(만원)": [120, 150, 180, 160, 210],
    "방문자수": [400, 480, 520, 490, 630],
}
df = pd.DataFrame(data)

# 2. 데이터프레임 출력
st.subheader("샘플 데이터프레임")
st.dataframe(df, use_container_width=True)

# 3. 간단한 차트 출력 (x축을 '월'로 지정)
st.subheader("월별 매출액 차트")
>>>>>>> 8ff9ee640be913d27aff9d5912e696046d243bd0
st.bar_chart(df.set_index("월")["매출액(만원)"])