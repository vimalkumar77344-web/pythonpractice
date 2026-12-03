from typing import Literal
from pydantic import BaseModel, Field

class agentconfig(BaseModel):
    agent_name:str
    mode:Literal["fast","accurate"]
    temperature: float= Field(default=0.7,ge=0.0,le=1.0)

config = agentconfig(agent_name="MyBot",mode="fast")
print(config)