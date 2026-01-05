"""
services.py
------------
Business logic layer for mini chat app.

Responsibilities:
- Handle user creation & retrieval
- Handle sending messages
- Handle retrieving all messages
- Validate data before storage
- Operate independently of UI (Streamlit)

SENIOR PRINCIPLES:
- Business logic is separate from UI
- Functions have clear input/output
- Storage is abstracted via JSON functions
"""

from typing import List, Dict
from core.models import User, Message
from storage.json_store import save_user, load_users, save_message, load_messages


# ----------------------------
# USER SERVICES
# ----------------------------
def create_user(username: str) -> Dict:
    """
    Create a new user and save to JSON storage.

    Args:
        username (str): The display name of the user

    Returns:
        dict: Dictionary representation of the created user

    Raises:
        ValueError: If username is empty
    """
    user = User(username)
    save_user(user.to_dict())
    return user.to_dict()


def list_users() -> List[Dict]:
    """
    Retrieve all users from storage.

    Returns:
        List[dict]: List of user dictionaries
    """
    return load_users()


# ----------------------------
# MESSAGE SERVICES
# ----------------------------
def send_message(user_id: str, username: str, content: str) -> Dict:
    """
    Create a message from a user and save to storage.

    Args:
        user_id (str): UUID of the sender
        username (str): Display name of the sender
        content (str): Message text

    Returns:
        dict: Dictionary representation of the message

    Raises:
        ValueError: If content is empty
    """
    message = Message(user_id, username, content)
    save_message(message.to_dict())
    return message.to_dict()


def list_messages() -> List[Dict]:
    """
    Retrieve all messages from storage.

    Returns:
        List[dict]: List of message dictionaries, sorted by timestamp
    """
    messages = load_messages()
    # Senior practice: sort by timestamp
    messages.sort(key=lambda m: m["timestamp"])
    return messages
