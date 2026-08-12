from chatbot import Chatbot
import streamlit as st

st.title("CHATBOT")

if "chatbot" not in st.session_state:
    st.session_state.chatbot=Chatbot()

if "messages" not in st.session_state:
    st.session_state.messages=[]

if st.button("New chat"):
    st.session_state.messages=[]
    st.rerun()
st.sidebar.title("Settings")

#display previous message
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

temperature=st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1
)

max_tokens=st.sidebar.slider(
    "Max Output Tokens",
    min_value=100,
    max_value=1000,
    value=500,
    step=100
)

#user input 
user_prompt=st.chat_input("Ask something......")

if user_prompt:
    #display messages of user
    with st.chat_message("user"):
        st.write(user_prompt)

    #save user message
    st.session_state.messages.append({
        "role":"user",
        "content":user_prompt
    })


    with st.chat_message("assistant"):
        response=st.session_state.chatbot.generate_response(
            st.session_state.messages
        )

        if response is None:
            st.error("Sorry, something went wrong. please try again")
        
        else:
            answer=""
            placeholder=st.empty()
            
            for chunk in response:
                text=chunk.choices[0].delta.content
            
                if text:
                    answer += text
                    placeholder.markdown(answer)

    st.session_state.messages.append({
        "role":"assistant",
        "content":answer
    })