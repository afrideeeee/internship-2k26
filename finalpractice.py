from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os
import time
app=FastAPI()

tasks= {}
next_id=1

class TaskIn(BaseModel):
    desc: str= Field(min_length=1)

@app.post('/todos', status_code=201)
def add_task(task: TaskIn):
    global next_id
    tasks[next_id]=task.desc
    created={'id': next_id, 'desc': task.desc}
    next_id += 1
    return created
@app.get('/todos')
def get_tasks():
    return [{'i':i, 'd': d} for i, d in tasks.items()]

@app.get('/todos/{id}')
def get_task(id: int):
    if id not in tasks:
        raise HTTPException(stats_code=404, detail='Resource Not Found')
    return {
        'id': id,
        'desc': tasks[id]
    }

@app.delete('/todos/{id}')
def delete_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail='Resource Not Found')
    del tasks[id]
    return {
        'message': 'Task Deleted Successfully'
    }

@app.put('/todos/{id}')
def update_task(id: int, task: TaskIn):
    if id not in tasks:
        raise HTTPException(status_code=404, detail='Resource Not Found')
    tasks[id]=task.desc
    return {'message': 'Task Updated Successfully'}

@app.patch('/todos/{id}')
def patch_task(id: int, task: TaskIn):
    if id not in tasks:
        raise Exception(status_code=404, detail='Resource Not Found')

    tasks[id]=task.model_dump
    return {'message': 'Task Updated Successfully'}

load_dotenv()
Model = 'gemini-4-hydrogen'
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

@app.post('/no-memory-bot')
def no_memory_bot():
    response=client.models.generate_content(
        model=Model,
        contents='Summarize function recursion in two lines.',
        config=types.GenerateContentConfig(
            system_instruction='You are a helpful assistant but a humorous one!'
        )
    )
    return {'response': response.text}

@app.post('/memory-bot')
def memory_bot():
    response=client.chats.create(
        model=Model,
        config=types.GenerateContentConfig(
            system_instruction='You are a helpful assistant but a humorous one!'
        )
    )
    chat=response.send_message('Summarize function recursion in two lines.')
    return {'response': chat.text}

@app.middleware('http')
async def get_response_time(request: Request, call_next):
    start=time.time()
    response=await call_next(request)
    end=(start-time.time()) * 1000
    response.headers['X-Process-Time']=str(end)
    return response