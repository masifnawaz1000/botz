import streamlit as st

st.markdown("""
<style>
.st-emotion-cache-yw8pof{
width: 100%;
padding: 6rem 1rem 10rem;
max-width: 90rem;
            }            
         </style>
""",unsafe_allow_html=True)

def render_bots_section():
    st.title("Bots Section")
    st.write("Click on an image to start chatting with a bot.")
    
    cols = st.columns(4)
    
    bot_images = [
        ("static/doc.jpg","Doctor"),
        ("static/marketting.jpg","Digital Marketer")
    ]
    
    for i, col in enumerate(cols):
        if i < len(bot_images):
            with col:
                img = st.image(bot_images[i][0], use_container_width=True,width=230)
                if st.button(f"Chat with a {bot_images[i][1]}"):
                    st.session_state.chat_window = f"Chatting with Bot {bot_images[i][1]}"

    if 'chat_window' in st.session_state:
        st.subheader(st.session_state.chat_window)
        st.text_area("Enter your message:")
        if st.button("Send"):
            st.write("Message sent!")

def render_chat_with_data_section():
    st.title("Chat with Data Section")
    st.write("In this section, you can chat with the uploaded data.")


st.sidebar.title("Navigation")
option = st.sidebar.selectbox("Choose an option", ("Bots", "Chat with Data"))
if option == "Bots":
    render_bots_section()
elif option == "Chat with Data":
    render_chat_with_data_section()



#.st-emotion-cache-yw8pof