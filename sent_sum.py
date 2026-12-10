from fastapi import FastAPI
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os


load_dotenv()
Model='gemini-4-hydrogen'
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY_2'))
app=FastAPI()

class chatRequest(BaseModel):
    body: str = Field(min_length=1)

class chatResponse(BaseModel):
    body: str

@app.post('/sentiment', response_model=chatResponse)
def sentiment_analyzer(data: chatRequest):
    response=client.models.generate_content(
        model=Model,
        contents=data.body,
        config=types.GenerateContentConfig(
            system_instruction='Just classify the text the user provides as positive/negative or neutral based on sentiment. Only one word reply.'
        )
    )
    return chatResponse(body=response.text)
@app.post('/summarizer', response_model=chatResponse)
def summarizer(data: chatRequest):
    response=client.models.generate_content(
        model=Model,
        contents= data.body,
        config=types.GenerateContentConfig(
            system_instruction='Summarize any text that the user enters in a maximun of one line.'
        )
    )
    return chatResponse(body=response.text)
