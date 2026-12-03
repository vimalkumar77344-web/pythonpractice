from fastapi import FastAPI
from pydantic import BaseModel
app =FastAPI()
class PromptRequest(BaseModel):
    question:str
@app.post("/ask")
async def ask_ai(req:PromptRequest):
    return{"answer":f"you ask:{req.question}"}