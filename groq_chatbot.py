import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

st.header("Siwish ChatBot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "stopped" not in st.session_state:
    st.session_state.stopped = False

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=1.5,
    max_tokens=200
)

if not st.session_state.stopped:
    user_input = st.text_input("You : ", key="chatbox")

    if st.button("Go"):
        if user_input.strip() != "":
            if user_input.lower() == "exit":
                st.session_state.stopped = True
                st.warning("Chatbot stopped. Refresh to start again.")
            else:
                st.session_state.chat_history.append(user_input)

                result = model.invoke(st.session_state.chat_history)

                st.session_state.chat_history.append(result.content)
                st.write("AI :", result.content)
        else:
            st.warning("Type something then click Go.")

if st.session_state.chat_history:
    st.subheader("Your Chat History:")
    for msg in st.session_state.chat_history:
        st.write(msg)