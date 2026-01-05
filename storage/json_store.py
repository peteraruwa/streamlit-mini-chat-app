"""
json_store.py
--------------
Handles persistent storage of users and messages using JSON files.

WHY:
- Keeps app state between sessions
- Storage is separate from models and UI
- Easy to replace JSON with database later
- Senior principle: separate concerns
"""

import os
import json
from typing import List, Dict

# File paths for storing data
USERS_FILE = "users.json"
MESSAGES_FILE = "messages.json"


# ----------------------------
# USERS
# ----------------------------
def save_user(user: Dict) -> None:
    """
    Save a user dictionary to users.json

    Args:
        user (dict): dictionary from User.to_dict()
    """
    users = load_users()
    users.append(user)
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


def load_users() -> List[Dict]:
    """
    Load all users from users.json

    Returns:
        List[dict]: List of user dictionaries
    """
    if not os.path.exists(USERS_FILE):
        return []
    with open(USERS_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            # Handle empty file
            return []


# ----------------------------
# MESSAGES
# ----------------------------
def save_message(message: Dict) -> None:
    """
    Save a message dictionary to messages.json

    Args:
        message (dict): dictionary from Message.to_dict()
    """
    messages = load_messages()
    messages.append(message)
    with open(MESSAGES_FILE, "w") as f:
        json.dump(messages, f, indent=4)


def load_messages() -> List[Dict]:
    """
    Load all messages from messages.json

    Returns:
        List[dict]: List of message dictionaries
    """
    if not os.path.exists(MESSAGES_FILE):
        return []
    with open(MESSAGES_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []
