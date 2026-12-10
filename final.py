from fastapi import FastAPI, HTTPException, Query, Request
from pydantic import BaseModel, Field
import re
import time
from google import genai
from dotenv import load_dotenv
import os
from google.genai import types

app=FastAPI()

@app.get('/hello')
def hello(name: str):
    return {
        'greeting': 'Hello ' + name
    }

@app.get('/square/{n}')
def get_square(n: int):
    return {
        'square': n ** 2
    }

@app.get('/greet')
def greet(name: str = 'Ali', times: int = Query(default=3, ge=1,le=10)):
    return {
        'greeting' : ("Hello, " + name + '!') * times
    }

class BMIRequest(BaseModel):
    weight_kg : float = Field(gt=0)
    height_m : float = Field(gt=0, lt=3)

class BMIResponse(BaseModel):
    bmi_ratio: float
    category: str

@app.post('/bmi', response_model=BMIResponse)
def calculate_bmi(data: BMIRequest):
    bmi = data.weight_kg / (data.height_m ** 2)
    if bmi < 18.5:
        category = 'underweight'
    elif bmi < 25:
        category = 'healthy_weight'
    elif bmi < 30:
        category = 'overweight'
    else:
        category = 'obese'

    return BMIResponse(bmi_ratio=bmi, category=category)

class CleanRequest(BaseModel):
    text: str
    lowercase: bool
    remove_punc: bool
    remove_numbers: bool = False

class CleanResponse(BaseModel):
    og_text: str
    clean_text : str

@app.post('/clean', response_model=CleanResponse)
def clean_text(data: CleanRequest):
    cleaned_text=data.text
    if data.lowercase:
        cleaned_text=data.text.lower()
    if data.remove_punc:
        cleaned_text=re.sub(r"[^\w\s]", '', cleaned_text)
    if data.remove_numbers:
            cleaned_text=re.sub(r'\d+', '', cleaned_text)
    cleaned_text=re.sub(r'\s+', ' ', cleaned_text).strip()

    return CleanResponse(og_text=data.text, clean_text=cleaned_text)

class TaskIn(BaseModel):
    desc: str

tasks={}
next_id=1

@app.post('/todo', status_code=201)
def add_task(data: TaskIn):
    global next_id
    tasks[next_id]=data.desc
    created={'id': next_id, 'value': data.desc}
    next_id += 1
    return created

@app.get('/todo')
def get_tasks():
    return [{'id': i, 'desc': desc} for i, desc in tasks.items()]

@app.get('/todo/{id}')
def get_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail='Resource not found')
    return tasks[id]

@app.delete('/delete/todo/{id}')
def delete_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail='Resource not found')
    del tasks[id]
    return {
        'message': 'Task deleted successfully'
    }

@app.middleware('http')
async def calc_response(request: Request, call_next):
    start=time.time()
    response = await call_next(request)
    total=(start - time.time()) * 1000
    response.headers['X-Process-Time']=str(total)
    return response

load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
Model='gemini-4-hydrogen'
class chatRequest(BaseModel):
    text: str = Field(min_length=1)

@app.post('/no-memory-bot')
def chat_nomem(data: chatRequest):

    chat=client.models.generate_content(
        model=Model,
        contents=data.text
    )

    return {
        'response': chat.text
    }

@app.post('/memory-bot')
def chat_bot(data: chatRequest):
    chat=client.chats.create(
        model=Model,
        config=types.GenerateContentConfig(
            system_instruction='You are a helpful assistant but a humorous one.'

        )
    )
    response=chat.send_message(data.text)
    return {
        'response': response.text
    }
