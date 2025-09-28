from typing import TypedDict, List
from enum import Enum

class RoleEnum(str, Enum):
    system = "system"
    user = "user"
    assistant = "assistant"

class Message(TypedDict):
    role: RoleEnum
    content: str

class MessagesState(TypedDict):
    history: List[Message]
    input: Message
    response: Message

class State(TypedDict):
    messages: MessagesState
    skip_tool: bool
    steps: List