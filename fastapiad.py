from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
import time
import re

app=FastAPI()

# class cleanRequest(BaseModel):
#     text: str = Field(min_length=1)
#     lowercase: bool = True
#     remove_punc: bool = True

# class cleanResponse(BaseModel):
#     original: str
#     cleaned: str
#     word_count: int

# class BMIRequest(BaseModel):
#     name: str = Field(min_length=2)
#     weight:  float = Field(gt=0)
#     height: float = Field(gt=0, lt=3)

# class BMIResponse(BaseModel):
#     name: str
#     bmi: float
#     category: str

# @app.post('/bmi', response_model=BMIResponse)
# def get_bmi(data: BMIRequest):
#     bmi = round(data.weight / (data.height ** 2), 2)
#     if bmi < 18.5:
#         category = 'underweight'
#     elif bmi < 25:
#         category = 'healthy weight'
#     elif bmi < 30:
#         category = 'overweight'
#     else:
#         category = 'obese'
#     return {
#         'name' : data.name,
#         'bmi': bmi,
#         'category' : category
#     }

# @app.post('/clean', response_model = cleanResponse)
# def clean_text(data: cleanRequest):
#     original_text = data.text
#     cleaned_text = original_text
#     if data.lowercase:
#         cleaned_text = cleaned_text.lower()
#     if data.remove_punc:
#         cleaned_text=re.sub(r"[^\w\s]", '', cleaned_text)
#     cleaned_text=re.sub(r'\s+', '', cleaned_text)
#     return {
#         'original': original_text,
#         'cleaned': cleaned_text,
#         'word_count': len(cleaned_text)
#     }

@app.middleware('http')
async def log_requests(request: Request, call_next):
    start_time=time.time()
    response=await call_next(request)
    duration=(time.time()-start_time) * 1000
    print(f"{request.method} {request.url} -> {response.status_code} in ({duration} ms).")
    response.headers['X-Process-Time']=str(duration)
    return response

class cleanRequest(BaseModel):
    text: str
    lowercase : bool = True
    clean_punc: bool = True
    remove_number: bool = True

class cleanResponse(BaseModel):
    original_text: str
    cleaned_text: str
    word_count: int

@app.post('/clean', response_model=cleanResponse)
def clean_text(data: cleanRequest):
    text=data.text
    if data.lowercase:
        text=text.lower()
    if data.clean_punc:
        text= re.sub(r'[^\w\s]','', text)
    if data.remove_number:
        text= re.sub(r'\d+', '', text)
    text= re.sub(r'\s+', '', text)
    return {
        'original_text': data.text,
        'cleaned_text': text,
        'word_count': len(text)
    }