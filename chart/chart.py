# pip install koreanize-matplotlib seaborn
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import koreanize_matplotlib  # Matplotlib 그래프에서 한글 표시

df = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "매출": [120, 150, 130, 180, 210]
})

st.subheader("1. Streamlit 기본 차트 출력하기.")

# 코드가 간단하고 마우스를 올려 값을 볼 수 있어요.
st.bar_chart(df, x="월", y="매출")

st.divider()

st.subheader("2. pyplot()으로 Seaborn 차트 출력하기.")
#st.pyplot()은 Matplotlib의 Figure를 보여주는 기능이라, 
# Seaborn처럼 Matplotlib 기반 라이브러리와 함께 사용할 수 있습니다. 
# 그래프 모양은 Seaborn·Matplotlib 코드에서 꾸미고, st.pyplot()은 화면에 출력하는 역할
# 색상, 제목, 축 등을 더 자유롭게 꾸밀 수 있어요.
# Matplotlib 그림이므로 st.pyplot()으로 화면에 표시합니다.
fig, ax = plt.subplots()
sns.barplot(data=df, x="월", y="매출", ax=ax, color="skyblue")
ax.set_title("월별 매출")
st.pyplot(fig)

st.divider()
st.title('Streamlit chart API vs pyplot() API')
st.markdown('''
| 구분 | Streamlit 차트 (`st.bar_chart` 등) | Matplotlib·Seaborn + `st.pyplot(fig)` |
|---|---|---|
| 사용법 | 간단해요. 데이터프레임을 바로 전달합니다. | 그래프와 축을 직접 만들어야 해요. |
| 꾸미기 | 색상, 축 등 세밀한 설정은 제한적이에요. | 제목, 색상, 범례, 축 등을 자유롭게 조절할 수 있어요. |
| 상호작용 | 기본 차트는 마우스를 올려 값을 확인할 수 있어요. | 기본적으로 정적인 이미지라 확대·툴팁 기능이 없어요. |
| 적합한 경우 | 빠른 데이터 확인, 간단한 대시보드 | 원하는 모양으로 꾸민 그래프, Seaborn 통계 그래프 |
| 한글 표시 | 브라우저에서 표시되어 보통 별도 폰트 설정이 필요 없어요. | 서버에 한글 폰트가 없으면 글자가 깨질 수 있어요. |
''')