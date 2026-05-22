from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent import process_user_input

app = FastAPI()

class UserInput(BaseModel):
    text: str
    session_id: str

@app.get("/")
def health():
    return {"status": "Voice AI Agent Running"}

@app.post("/chat")
def chat(user: UserInput):
    response = process_user_input(user.text, user.session_id)
    return response 
