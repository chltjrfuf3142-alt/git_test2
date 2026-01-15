import streamlit as st
import random
import datetime

st.title("로또 번호 생성기")
st.subheader("로또 번호를 생성해드립니다!")
st.text("아래 버튼을 눌러 로또 번호를 생성하세요.")
def generate_lotto_numbers():
    numbers = set()
    while len(numbers) < 6:
        lotto = random.randrange(1, 46)
        numbers.add(lotto)
    return numbers

if st.button("로또 번호 생성"):
    for i in range(1,6):
        st.subheader(f"{i}번째 추천 로또 번호: {generate_lotto_numbers()}")
    st.write("행운을 빕니다! 🍀")
    