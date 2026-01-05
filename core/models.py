"""
models.py
---------
Defines the data models for the mini chat app: User and Message.

SENIOR PRINCIPLE:
- Models are responsible for data and validation only
- Serialization (to_dict) is included for JSON storage
- No UI or Streamlit logic here
"""

from core.utils import generate_id, current_timestamp


class User:
    """
    Represents a chat user in the system.

    Fields:
    - id: Unique UUID for the user
    - username: Display name
    - created_at: Timestamp of creation
    """

    def __init__(self, username: str):
        """
        Initialize a user.

        Args:
            username (str): User's display name

        Raises:
            ValueError: If username is empty or whitespace
        """
        if not username or not username.strip():
            raise ValueError("Username cannot be empty")

        self.id = generate_id()
        self.username = username.strip()
        self.created_at = current_timestamp()

    def to_dict(self) -> dict:
        """
        Convert User object to dictionary for storage.

        Returns:
            dict: {id, username, created_at}
        """
        return {
            "id": self.id,
            "username": self.username,
            "created_at": self.created_at
        }


class Message:
    """
    Represents a chat message.

    Fields:
    - id: Unique UUID for the message
    - user_id: UUID of sender
    - username: Display name of sender
    - content: Message text
    - timestamp: When message was sent
    """

    def __init__(self, user_id: str, username: str, content: str):
        """
        Initialize a message.

        Args:
            user_id (str): UUID of sender
            username (str): Sender's display name
            content (str): Message text

        Raises:
            ValueError: If content is empty or whitespace
        """
        if not content or not content.strip():
            raise ValueError("Message content cannot be empty")

        self.id = generate_id()
        self.user_id = user_id
        self.username = username.strip()
        self.content = content.strip()
        self.timestamp = current_timestamp()

    def to_dict(self) -> dict:
        """
        Convert Message object to dictionary for JSON storage.

        Returns:
            dict: {id, user_id, username, content, timestamp}
        """
        return {
            "id": self.id,
            "user_id": self.user_id,
            "username": self.username,
            "content": self.content,
            "timestamp": self.timestamp
        }
