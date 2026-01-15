import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime as dt
import datetime



st.title("이것이 타이틀이다")
st.header("이것이 헤더")
st.subheader("이것이 서브헤더")
st.text("이것이 일반 텍스트입니다.")

st.title('스마일 : 😊')
st.caption("캡션 한번 넣어봤음")
st.markdown("**최석렬** *최석렬* ~최석렬~ **굵게** _기울임_ ~~취소선~~")

# 코드 표시
sample_code = '''
def hello_world():
    print("Hello, World!")
'''
st.code(sample_code, language='python')

# 마크다운 문법 지원
st.markdown("텍스트의 색상을 :green[초록색]으로, 그리고 **:blue[파란색]** 볼드체를 설정할 수 있다")
st.markdown(":green[$\sqrt{x^2 + y^2}= 1$]와 같은 수학식도 표현 가능하다.")
st.latex(r'\sqrt{x^2 + y^2}= 1')

# dataframe 생성
st.title("데이터프레임 출력하기")

dataframe = pd.DataFrame(
    {"first column": [1,2,3,4,],
    "second column": [10,20,30,40,]
    }
)

#dataframe
st.dataframe(dataframe)

#테이블 출력
st.table(dataframe)

# 메트릭
st.metric(label="온도", value="25 °C", delta="1.2 °C")
st.metric(label="삼성전자", value="150,000 원", delta="+3800 원")

#컬럼으로 영역 나누어 표기
col1, col2, col3 = st.columns(3)
col1.metric(label="USD", value="1,200 KRW", delta="-5 KRW")
col2.metric(label="EUR", value="1,350 KRW", delta="+10 KRW")
col3.metric(label="JPY", value="11 KRW", delta="0 KRW")

#버튼 클릭 생성
button = st.button("집가고싶다")
if button:
    st.write(":blue[나도 집가고 싶다]")    

agree = st.checkbox("집에 가고싶다", key="home")
if agree:
    st.write(":green[나도 집에 가고 싶다]")

# 라디오 버튼
radio = st.radio("집에 가고 싶은지 고르시오", ("가고싶다", "안가고싶다"),
index=None)
if radio == "가고싶다":
    st.write(":blue[나도 집에 가고 싶다]")
else:
    st.write(":red[집에 안가고 싶다니..]")

# 셀렉트박스
favorite_color = st.selectbox(
    '집에 가고 싶은 이유는?',
    ('피곤해서', '심심해서', '기타')
)
st.write('내가 집에 가고 싶은 이유는:', favorite_color)

# 멀티셀렉트박스
options = st.multiselect(
    '집에 가고 싶은 이유를 모두 고르시오',
    ['피곤해서', '심심해서', '기타']
)
st.write('내가 집에 가고 싶은 이유는:', options)

# 슬라이더
age = st.slider('집에 가고 싶은 정도는?', 0, 100, 50)
st.write('나는 집에 가고 싶은 정도는:', age)    

value = st.slider('집에 가고 싶은 시간대는?', 
    min_value = dt(2024, 1, 1, 0, 0),
    max_value = dt(2024, 1, 1, 23, 59),
    value = dt(2024, 1, 1, 18, 0),
    format = "HH:mm"  
)
st.write('나는 집에 가고 싶은 시간대는:', value.strftime("%H:%M"))

# # 날짜 선택
# start_time = st.slider(
#     "언제 약속을 잡는것이 좋을까?",
#     min_value=min_date,
#     max_value=max_date,
#     value=default_date, # 중복 제거
#     step=datetime.timedelta(days=1), # 하루 단위 이동
#     format="YYYY-MM-DD HH:mm"
# )
# st.write("약속 잡힌 시간:", start_time)

#텍스트 입력
title=st.text_input(
    label = "집에 가고 싶은 이유를 입력하세요",
    placeholder = "집에 가고 싶은 이유는 ..."
)
st.write("내가 집에 가고 싶은 이유는:", title)

#숫자 입력
number = st.number_input(
    label = "집에 가고 싶은 횟수를 입력하세요",
    min_value = 0,
    max_value = 100,
    value = 10,
    step = 1
)

# 파일 다운로드 버튼 생성
st.download_button(
    label="CSV 다운로드",
    data = dataframe.to_csv(index=False).encode('utf-8'),
    file_name = "data.csv",
    mime = "text/csv"
)
