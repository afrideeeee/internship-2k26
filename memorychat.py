import os
from fastapi import FastAPI
from pydantic import Field, BaseModel
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()
Model='gemini-4-hydrogen'
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
app=FastAPI()
sessions={}

class ChatRequest(BaseModel):
    body: str = Field(min_length=1)
    session_id: str | None = None

class ChatResponse(BaseModel):
    answer: str
    session_id: str

@app.post('/chat', response_model=ChatResponse)
def chat_bot(data: ChatRequest):
    sid=data.session_id
    chat=sessions.get(sid)

    if chat is None:
        chat=client.chats.create(
            model=Model,
            config=types.GenerateContentConfig(
                system_instruction='You are a helpful assistant but a humorous one'
            )
        )
        sessions[sid]=chat

    response=chat.send_message(data.body)
    return ChatResponse(answer=response.text, session_id=sid)