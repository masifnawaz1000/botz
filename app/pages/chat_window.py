import streamlit as st
from typing import Literal
from dataclasses import dataclass
from app.models.base import Llm
from app.constants import PROMPTS
from langchain_core.messages.ai import AIMessage
from app.constants import COLUMNS, BOT_IMAGES
from app.models.agents import


@dataclass
class Message:
    """class for keeping record of chat messages"""
    origin: Literal["human", "ai"]
    message: str
    visual: st.plotly_chart

def clean_session_state():
    try:
        del st.session_state["chat_window"]
        del st.session_state["close-button"]
    except:
        pass

def initialize_session_state():
    if "history" not in st.session_state:
        st.session_state.history = []
    if "token_count" not in st.session_state:
        st.session_state.token_count = 0
    if "chat_window" not in st.session_state:
        st.session_state.chat_window = ""
    if "chains" not in st.session_state:
        st.session_state.chains  = {}
    if st.session_state.chat_window != "" and st.session_state.chat_window not in st.session_state.get("chains"):
        st.session_state.chains[st.session_state.chat_window] = Llm(PROMPTS[st.session_state.chat_window])
    if "active_chain" not in st.session_state or st.session_state.chat_window != "":
        st.session_state.active_chain = st.session_state.chains[st.session_state.chat_window]
    try:
        del st.session_state["close-chat"]
        del st.session_state["chat-form"]
    except:
        pass


def on_click_callback():
    human_prompt = st.session_state.human_prompt
    llm_response = st.session_state.active_chain.invoke(human_prompt)
    #print(llm_response)
    plot = None
    st.session_state.history.append(Message("human", human_prompt, None))
    if "msg" in llm_response:
        st.session_state.history.append(Message("ai", llm_response["msg"], None))
    elif "charts" in llm_response:
        st.session_state.history.append(Message("ai", None, plot))

    st.session_state.token_count += 0
    return False


def twd_on_click_callback():
    human_prompt = st.session_state.human_prompt

    llm_response = st.session_state.active_chain.invoke(human_prompt)
    #print(llm_response)
    plot = None
    st.session_state.history.append(Message("human", human_prompt, None))
    if "msg" in llm_response:
        st.session_state.history.append(Message("ai", llm_response["msg"], None))
    elif "charts" in llm_response:
        st.session_state.history.append(Message("ai", None, plot))

    st.session_state.token_count += 0
    return False


# Session
def set_the_session_states(*args):
    st.session_state.chat_window = args[0]


# Rendering
def render_chat_with_data_section():
    # db = sqlite3.connect("file::memory:?cache=shared")
    st.title("Chat With The Data")
    chat_placeholder = st.container(height=500)
    prompt_placeholder = st.form("chat-form")
    with prompt_placeholder:
        st.markdown("**Chat** - _press Enter to Submit_ ")
        cols = st.columns((6, 1))
        cols[0].text_input(
            "Chat", value="Hello bot", key="human_prompt", label_visibility="collapsed"
        )
        cols[1].form_submit_button("Submit", type="primary",on_click=twd_on_click_callback)

    with chat_placeholder:
        if "active_chain" in st.session_state:
            for index,chat in enumerate(st.session_state.active_chain.memory['chat_history']): #self.__memory.load_memory_variables({})
                index=type(chat)==AIMessage# False for human
                div = f"""
                <div class='chat-row  {'' if index else 'row-reverse'}'>
                <img class='chat-icon' src="app/static/icons/{'bot.png' if index else 'user.png'}" width=32 height=32 >
                <div class="chat-bubble
                {'ai-bubble' if index else 'human-bubble'}">
                    &#8203;{chat.content if chat.content is not None else st.plotly_chart(chat.visual)}
                </div>
                 </div>
                """
                st.markdown(div, unsafe_allow_html=True)


def render_simple_chat_section():
    initialize_session_state()
    st.title(f"Chat With {st.session_state.chat_window}")
    st.button("Close", on_click=clean_session_state, key="close-button")
    # db = sqlite3.connect("file::memory:?cache=shared")
    chat_placeholder = st.container(height=500)
    prompt_placeholder = st.form("chat-form")
    with prompt_placeholder:
        st.markdown("**Chat** - _press Enter to Submit_ ")
        cols = st.columns((6, 1))
        cols[0].text_input(
            "Chat", value="Hello bot", key="human_prompt", label_visibility="collapsed"
        )
        cols[1].form_submit_button("Submit", type="primary", on_click=on_click_callback)

    with chat_placeholder:
        if "active_chain" in st.session_state:
            for index,chat in enumerate(st.session_state.active_chain.memory['chat_history']): #self.__memory.load_memory_variables({})
                index=type(chat)==AIMessage# False for human
                div = f"""
                <div class='chat-row  {'' if index else 'row-reverse'}'>
                <img class='chat-icon' src="app/static/icons/{'bot.png' if index else 'user.png'}" width=32 height=32 >
                <div class="chat-bubble
                {'ai-bubble' if index else 'human-bubble'}">
                    &#8203;{chat.content if chat.content is not None else st.plotly_chart(chat.visual)}
                </div>
                 </div>
                """
                st.markdown(div, unsafe_allow_html=True)


def render_bots_section():
    with st.container():
        st.title("Bots Section")
        st.write("Click on an image to start chatting with a bot.")

        cols = BOT_IMAGES.__len__() if BOT_IMAGES.__len__() > COLUMNS else COLUMNS # image looks good in column structure, image will expand if used less columns
        cols = st.columns(cols)

        for i, col in enumerate(cols):
            if i < len(BOT_IMAGES):
                with col:
                    img = st.image(BOT_IMAGES[i][0], use_container_width=True, width=230)
                    st.button(f"Chat with a {BOT_IMAGES[i][1]}", on_click=set_the_session_states,
                              args=(BOT_IMAGES[i][1],), key=i)