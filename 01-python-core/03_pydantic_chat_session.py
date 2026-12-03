from typing import Literal
from pydantic import BaseModel
class Message(BaseModel):
    role:Literal["user","assistant"]
    content:str
class ChatSession(BaseModel):
    user_id: int
    history:list[Message]
session = ChatSession(
    user_id=101,
    history=[
        {"role":"user","content":"hii"},
        {"role":"assistant","content":"hello!"}
    ]
)
print(session.model_dump())
print(session.model_dump_json())