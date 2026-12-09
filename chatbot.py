from google import genai
import os
from pydantic import BaseModel, Field
from google.genai import types
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
Model='gemini-4-hydrogen'
app=FastAPI()

class ChatRequest(BaseModel):
    body: str = Field(min_length=20)

class ChatResponse(BaseModel):
    answer: str

@app.post('/chat', status_code=201, response_model=ChatResponse)
def chat_bot(req: ChatRequest):
    response=client.models.generate_content(
        model= Model,
        contents= req.body
    )
    return ChatResponse(answer=response.text)
    



# response=client.models.generate_content(
#     model='gemini-4-hydrogen',
#     contents='Explain recursion in two sentences.'
# )

