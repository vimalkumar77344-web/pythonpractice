from typing import Literal
from typing import TypedDict

class Message(TypedDict):
    role:Literal["user","assistant"]
    content:str
chat_history:list[Message]=[
    {"role":"user","content":"hello ai"}
]
print(chat_history)
