import streamlit as st

# Initialize session state to store conversation history
if 'messages' not in st.session_state:
    st.session_state['messages'] = []

# Function to simulate an AI response (you can replace this with any AI model)
def ai_response(user_message):
    # For demonstration purposes, AI just echoes the user's message
    return f"AI: You said '{user_message}'"

# Display title
st.title("Chat with AI Agent")

# Display conversation history
st.write("### Conversation")

# Create a scrollable container for the chat messages
message_container = st.container()

with message_container:
    # Display each message from the conversation history
    for message in st.session_state['messages']:
        st.write(message)

# Input box for the user to type their message
user_message = st.text_input("You:", key="input_message")

# When the user submits a message
if st.button("Send") and user_message:
    # Add user message to the conversation
    st.session_state['messages'].append(f"You: {user_message}")

    # Get AI response (replace this with your AI function or model)
    ai_reply = ai_response(user_message)
    st.session_state['messages'].append(ai_reply)

    # Clear input box after sending message
    st.session_state.input_message = ""

    # Scroll to the bottom of the chat window
    st.experimental_rerun()

# Ensure the page layout is scrollable
st.markdown(
    """
    <style>
    .streamlit-expanderHeader {
        font-size: 18px;
        font-weight: bold;
    }
    .css-1d391kg {
        overflow-y: auto;
        height: 300px;
    }
    </style>
    """,
    unsafe_allow_html=True
)
