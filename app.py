from chatbot import Chatbot
import streamlit as st

def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
st.set_page_config(
    page_title="AI CHATBOT",
    page_icon="🤖",
    layout="wide"
)

load_css()

if "messages" not in st.session_state:
    st.session_state.messages=[]

# Header — stays in normal document flow, no fixed/sticky needed.
# It never moves because it lives OUTSIDE the scrolling container below.
st.markdown(
    """
    <div class="app-header">
        <div class="main-title">AI Chatbot</div>
        <div class="subtitle">Powered by Ollama • Llama 3.1 8B</div>
    </div>
    """,
    unsafe_allow_html=True
)


with st.sidebar:
    st.header("Settings")

    if st.button("New chat",use_container_width=True):
        st.session_state.messages=[]
        st.rerun()

    st.divider()
    st.subheader("Model")
    st.write("Llama 3.1 8B")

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

    st.divider()
    st.subheader("Personality")
    personality=st.selectbox(
        "Choose personality",[
            "Default",
            "Friendly",
            "Professional",
            "Teacher",
            "Consise"
        ]
    )

if "chatbot" not in st.session_state:
    st.session_state.chatbot=Chatbot()


# Scrollable message area — only THIS scrolls, not the whole page,
# which is what keeps the header (and the sidebar) permanently visible.
# Adjust height to taste, or make it dynamic based on viewport if needed.
chat_container = st.container(height=550,border=False)

with chat_container:
    if not st.session_state.messages:
        st.markdown(
            """
            <div class="welcome">
                <h2>👋 Welcome!</h2>
                <p>Ask me anything to get started.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Display previous messages
    for message in st.session_state.messages:
        with st.chat_message(
            message["role"],
            avatar="user" if message["role"] == "user" else "assistant"
        ):
            st.write(message["content"])


#user input
user_prompt=st.chat_input("Ask something......")

if user_prompt:
    with chat_container:
        #display messages of user
        with st.chat_message("user", avatar="user"):
            st.write(user_prompt)

        #save user message
        st.session_state.messages.append({
            "role":"user",
            "content":user_prompt
        })

        with st.chat_message("assistant", avatar="assistant"):
            response=st.session_state.chatbot.generate_response(
                st.session_state.messages,
                temperature,
                max_tokens,
                personality
            )

            if response is None:
                st.error("Sorry, something went wrong. please try again")

            else:
                answer=""
                placeholder=st.empty()

                for chunk in response:
                    text=chunk["message"]["content"]

                    if text:
                        answer+=text
                        placeholder.markdown(answer)

        st.session_state.messages.append({
            "role":"assistant",
            "content":answer
        })