from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
import time

app=FastAPI()
class BMIRequest(BaseModel):
    weight: float =Field(gt=0)
    height: float =Field(lt=3)

class BMIResponse(BaseModel):
    bmi: float
    category: str
@app.post('/bmi', response_model=BMIResponse)
def calculate_bmi(data: BMIRequest):
    bmi = data.weight/(data.height ** 2)
    if bmi < 18.5:
        category='underweight'
    elif bmi < 25:
        category='healthy weight'
    elif bmi < 30:
        category = 'overweight'
    else:
        category='obese'
    return BMIResponse(bmi=bmi, category=category)


# class Task(BaseModel):
#     title: str = Field(min_length=2)

tasks = {}      # id -> description
next_id = 1

class TaskIn(BaseModel):
    desc: str = Field(min_length=1)

@app.post('/todos', status_code=201)
def add_task(task: TaskIn):
    global next_id
    tasks[next_id] = task.desc
    created = {'id': next_id, 'desc': task.desc}
    next_id += 1
    return created

@app.get('/todos')
def get_tasks():
    return [{'id': i, 'desc': d} for i, d in tasks.items()]

@app.get('/todos/{id}')
def get_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail='Task not found')
    return {'id': id, 'desc': tasks[id]}

@app.delete('/todos/{id}')
def delete_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail='Task not found')
    del tasks[id]
    return {'message': 'Task deleted'}

@app.middleware('http')
async def log_requests(request: Request, call_next):
    start=time.time()
    response=await call_next(request)
    end=(start - time.time()) * 1000
    response.headers['X-Process-Time']=str(end)
    return response