import streamlit as st

st.title('로그인 폼')

c1, c2 = st.columns(2)

with c1:
    user_id = st.text_input(
        'ID:',
    )

with c2:
    user_pw = st.text_input(
        'PW:',
        type='password'
    )
login_btn = st.button('로그인')

db_id = 'admin'
db_pw = '1234'
if login_btn:
    if user_id==db_id and user_pw==db_pw:
        st.toast(f'{user_id}님 반갑습니다')
    else:
        st.toast('아이디/비밀번호를 확인하세요')