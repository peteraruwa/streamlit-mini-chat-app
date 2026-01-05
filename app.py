"""
app.py
------
Streamlit UI for Multi-User Mini Chat App

FEATURES:
1. Each browser session picks a username (session only)
2. Send messages
3. Display all messages from all users in order

SENIOR PRACTICES:
- Separation of concerns: UI ↔ Services ↔ Models ↔ Storage
- Session state for per-user info
- Messages sorted by timestamp
- Validation handled in services/models
"""

import streamlit as st
from core.services import create_user, send_message, list_messages

# ----------------------------
# SESSION STATE SETUP
# ----------------------------
if "user" not in st.session_state:
    st.session_state.user = None  # Store current user in session

# ----------------------------
# APP TITLE
# ----------------------------
st.title("💬 Multi-User Mini Chat App")

# ----------------------------
# USER JOIN
# ----------------------------
if st.session_state.user is None:
    st.subheader("Enter a username to join the chat")
    username_input = st.text_input("Username")
    if st.button("Join Chat"):
        try:
            user = create_user(username_input)
            st.session_state.user = user
            st.success(f"Welcome, {user['username']}!")
        except ValueError as e:
            st.error(str(e))
    st.stop()  # Stop execution until username is set

# ----------------------------
# SEND MESSAGE
# ----------------------------
st.subheader("Send a Message")

with st.form("send_message_form"):
    message_content = st.text_input("Your message")
    submitted = st.form_submit_button("Send")
    if submitted:
        try:
            send_message(
                user_id=st.session_state.user["id"],
                username=st.session_state.user["username"],
                content=message_content
            )
            st.success("Message sent!")
        except ValueError as e:
            st.error(str(e))

# ----------------------------
# DISPLAY MESSAGES
# ----------------------------
st.subheader("Chat Feed")

messages = list_messages()
if not messages:
    st.info("No messages yet. Be the first to send one!")
else:
    # Show last 20 messages to keep UI clean
    for msg in messages[-20:]:
        st.markdown(
            f"**{msg['username']}** ({msg['timestamp']}): {msg['content']}"
        )
