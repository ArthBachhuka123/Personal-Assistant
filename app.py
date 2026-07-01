import streamlit as st
import requests

# create the title for the page
st.title("🤝 Your Personal Assistant")

# add subheader
st.subheader("What can your personal assistant do?")

# create a list of what your assistant can do
st.markdown("""
            1. Answer questions on various topics.   
            2. Arrange Calendar events and meetings.  
            3. Read your emails and send replies, can even summarize them for you.
            4. Manage your tasks and to-do lists.
            5. Take quick notes for you.
            6. Track your expenses and budgeting.
            """)

# add chats subheader
st.subheader("💬 Chat with your assistant")

# create a session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# create a chat input box
user_message = st.chat_input()

      
# if user sends a message
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        # append the user message to message history
        st.session_state.messages.append({"role": "user", "content": user_message})
    
    # send the user message to the n8n webhook
    try:
        response = requests.post(
            "https://digressional-pandora-excludible.ngrok-free.dev/webhook/b391cc7b-2a04-42fd-9678-355f48eda0ce",  # replace with your n8n webhook URL
            json={"message": user_message},
            headers={"ngrok-skip-browser-warning": "69420"}
        )
        response.raise_for_status()
        # get the AI response from webhook
        response_json = response.json()
        if isinstance(response_json, list) and len(response_json) > 0 and "output" in response_json[0]:
            ai_response = response_json[0]["output"]
        elif isinstance(response_json, dict) and "output" in response_json:
            ai_response = response_json["output"]
        else:
            ai_response = f"**Error**: Unexpected JSON format received: `{response_json}`"
    except requests.exceptions.JSONDecodeError:
        ai_response = f"**Error**: Webhook returned invalid JSON. Response text: `{response.text}`"
    except Exception as e:
        ai_response = f"**Error**: Failed to get response from webhook. Details: {e}"
    
    # display the AI response in chat
    with st.chat_message("assistant"):
        st.markdown(ai_response)
        # append the AI response to message history
        st.session_state.messages.append({"role": "assistant", "content": ai_response})