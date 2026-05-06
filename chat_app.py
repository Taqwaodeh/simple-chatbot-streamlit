import streamlit as st

st.set_page_config(page_title="Simple Chatbot", page_icon="🤖")

st.title("My Simple Chatbot 🤖")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Mock response function (NO AI)
def generate_response(text):
    text = text.lower()

    if "hello" in text:
        return "Hi there! 👋"
    elif "how are you" in text:
        return "I'm just a bot, but I'm doing great 😄"
    elif "whats your name" in text:
        return "I'm a simple chatbot built with Streamlit 🤖"
    elif "bye" in text:
        return "Goodbye! Have a nice day 👋"
    else:
        return "I don't understand yet 🤔"

# Chat input
user_input = st.chat_input("Type something...")

if user_input:
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # Generate response
    response = generate_response(user_input)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)