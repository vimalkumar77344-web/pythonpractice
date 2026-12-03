import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class PromptRequest(BaseModel):
    question: str
@app.get("/")
def home():
    return {"message":"my frist ai server run successfull !"}
@app.post("/ask")
async def ask_ai(req:PromptRequest):
    return {
        "user_asked":req.question,
        "ai_reply":f"i heared your question:{req.question}"
    }
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)