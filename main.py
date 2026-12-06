
from langchain_openai import ChatOpenAI
import streamlit as st

st.title("인공지능 시인")
subject = st.text_input("시의 주제를 입력해주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    with st.spinner("시 작성중 ..."):
        try:
            chat_model = ChatOpenAI(
                model="gpt-4o-mini",
                api_key=st.secrets["OPENAI_API_KEY"]
            )
            result = chat_model.invoke(subject + "에 대한 시를 써줘")
            st.write(result.content)
        except Exception as e:
            st.error(type(e).__name__)
            st.write("오류 코드:", getattr(e, "status_code", None))
            st.write("상세 코드:", getattr(e, "code", None))

