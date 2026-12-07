import streamlit as st
import pandas as pd

st.title('3_text_code_latex.py')

# API 설명
# st.code()	코드 블록	소스 코드 출력
# st.latex()	수학 수식	공식 표현

st.title('1. 코드 출력')

sql_code = '''
SELECT
    department,
    AVG(salary) AS avg_salary
FROM employees
GROUP BY department;
'''

st.code(sql_code, language='sql')


st.title('2. 수학 수식 출력')

# LaTeX는 수학 공식이나 통계 수식을 표현하기 위한 문법이다.
# - \frac{a}{b} : 분수
# - \sqrt{x} : 제곱근
# - \sum : 합계 기호
# - \bar{x} : 평균 기호
# - \sigma : 표준편차 기호
#  r'' : raw string  리터럴로, 문자열 안의 백슬래시(\)를 이스케이프 문자로 해석하지 않고 있는 그대로 문자로 전달.

# 피타고라스 정리
st.latex(r'a^2 + b^2 = c^2')

# 평균 공식
st.latex(r'\bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i')

# 표준편차 공식
st.latex(
    r'\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\mu)^2}'
)