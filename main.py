from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import asyncio
import time

app = FastAPI()

# class Student(BaseModel):
#     name: str
#     marks: float

# class Person(BaseModel):
#     name: str
#     weight: float
#     height: float

# @app.get('/')
# def root():
#     return{'message': 'Hello World'}

# @app.get('/square/{n}')
# def get_square(n: int):  # Datatype should be specified because it is treated as a string by default
#     return {'square': n**2}

# @app.get('/greet/{name}')
# def greet(name: str):
#     if len(name)<2:
#         raise HTTPException(status_code=400, detail="Name must be at least 2 characters long")
#     return {'greetings': 'Hello, '+ name}

# @app.get('/reverse/{text}')
# def reverse_string(text: str):
#     reverse=text[::-1]
#     return {'reversed': reverse}

# @app.get('/add')
# def add_numbers(a: int, b: int ):
#     return {
#         'a': a,
#         'b': b,
#         'sum': a+b
#     }

# @app.get('/calc')
# def calculate(a: int, b: int, op: str):
#     if op == '+':
#         return {
#             'sum': a + b
#         }
#     elif op == '-':
#         return {
#             'diff': a - b
#         }
#     elif op == '*':
#         return {
#             'prod': a * b
#         }
#     elif op == '/':
#         if b == 0:
#                 raise HTTPException(status_code=400, detail="The second number cannot be zero")
#         return {
#             'quot': a / b
#         }
#     else:
#         raise HTTPException(status_code=400, detail="Invalid operator entered!")

# @app.get('/numbers')
# def get_numbers(limit: int, even_only: bool= False):
#     numbers=list(range(1, limit + 1))
#     if even_only:
#         numbers=[num for num in numbers if num % 2==0]

#     return {
#         'numbers': numbers
#     }

# @app.post('/grade')
# def set_grade(student: Student):
#     if student.marks < 0 or student.marks > 100:
#         raise HTTPException(status_code=422, detail="Invalid entry for marks")
#     if student.marks >= 90:
#         grade='A'
#     elif student.marks >= 80:
#         grade='B'
#     elif student.marks >= 70:
#         grade= 'C'
#     elif student.marks >= 60:
#         grade = 'D'
#     else:
#         grade = 'F'
#     return {
#         'name': student.name,
#         'marks': student.marks,
#         'grade': grade
#     }

# @app.post('/bmi')
# def calc_bmi(person: Person):
#     if person.weight < 0 or person.height < 0:
#         raise HTTPException(status_code=400, detail='Invalid Entry')
#     bmi = person.weight / (person.height**2)
#     if bmi >= 30:
#         category = 'obese'
#     elif bmi >= 25 and bmi < 30:
#         category = 'overweight'
#     elif bmi >= 18.5 and bmi < 25:
#         category = 'healthy weight'
#     elif bmi < 18.5:
#         category = 'underweight'

#     return {
#         'name': person.name,
#         'bmi': bmi,
#         'category': category
#     }

# class TextInput(BaseModel):
#     text: str

# @app.post('/word-count')
# def count_words(data: TextInput):
#     words = data.text.lower().split()
#     word_frequency = {}
#     for word in words:
#         if word not in word_frequency:
#             word_frequency[word]=1
#         else:
#             word_frequency[word]+=1
#     return {
#         'count': len(words),
#         'frequencies': word_frequency
#     }

# next_id=1
# tasks={}
# class ToDo(BaseModel):
#     title: str
#     done: bool = False

# @app.post('/todos', status_code=201)
# def create_task(todo: ToDo):
#     global next_id
#     tasks[next_id] = todo
#     next_id += 1
#     return {
#         'id': next_id - 1,
#         'title': todo.title,
#         'done': todo.done
#     }

# @app.get('/todos')
# def get_tasks(done: bool | None = None):
#     if done is None:
#         return tasks
#     return { task_id: task for task_id, task in tasks.items() if task.done == done }

# @app.get('/todos/{id}')
# def get_task(id: int):
#     if id not in tasks:
#         raise HTTPException(status_code=404, detail='Task does not exist')
#     return tasks[id]

# @app.put('/todos/{id}')
# def update_task(id: int, todo: ToDo):
#     if id not in tasks:
#         raise HTTPException(status_code=404, detail='Task does not exist')
#     tasks[id] = todo
#     return {
#         'id': id,
#         'title': todo.title,
#         'done': todo.done
#     }

# @app.delete('/todos/{id}')
# def delete_task(id: int):
#     if id not in tasks:
#         raise HTTPException(status_code=404, detail='Task does not exist')
#     del tasks[id]
#     return {
#         'message': 'Task deleted successfully'
#     }

# @app.get('/slow')
# async def display():
#     await asyncio.sleep(3)
#     return {
#         'message': 'naacho bkl'
#     }

# @app.get('/slow-sync')
# def slow_sync():
#     time.sleep(3)
#     return {
#         'message': 'naacho bkl'
#     }

# class Stud(BaseModel):
#     name: str
#     age: int
#     marks: float

# students = {}
# @app.post('/students/add')
# def add_student(student: Stud):
#     if student.name in students:
#         raise HTTPException(status_code=409, detail='Student already present')
#     students[student.name]=student
#     return {
#         'message': 'student added successfully'
#     }
# @app.get('/students/top')
# def get_top_student():
#     if not students:
#         raise HTTPException(status_code=404, detail='No students present')
#     top_student=max(students.values(), key=lambda s:s.marks)
#     return {
#         'name': top_student.name,
#         'age': top_student.age,
#         'marks': top_student.marks
#     }

@app.get('/palindrome/{word}')
def check_palindrome(word: str):
    w = word.lower()
    return {'word': word, 'is_palindrome': w == w[::-1]}

@app.get('/fizzbuzz')
def get_fizzbuzz(n: int):
    if n < 1:
        raise HTTPException(status_code=400, detail='n must be at least 1')
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append('fizzbuzz')
        elif i % 3 == 0:
            result.append('fizz')
        elif i % 5 == 0:
            result.append('buzz')
        else:
            result.append(i)
    return {'fizzbuzz': result}

@app.get('/convert')
def do_convert(value: float, unit: str):
    if unit == 'c':
        return {'fahrenheit': round(value * 9/5 + 32, 2)}
    elif unit == 'f':
        return {'celsius': round((value - 32) * 5/9, 2)}
    raise HTTPException(status_code=400, detail='unit must be c or f')

class Rectangle(BaseModel):
    width: float = Field(gt=0)
    height: float = Field(gt=0)

@app.post('/rectangle')
def calc_rectangle(rect: Rectangle):
    return {
        'area': rect.width * rect.height,
        'perimeter': 2 * (rect.width + rect.height)
    }

Books={}
next_id=1
class Book(BaseModel):
    title: str
    author: str
    year: int

@app.post('/books', status_code=201)
def add_book(book: Book):
    global next_id
    if book.title in [b.title for b in Books.values()]:
        raise HTTPException(status_code=409, detail='Book already exists')
    Books[next_id]=book
    next_id+=1
    return {
        'message': 'Book added successfully'
    }

@app.get('/books')
def search_book(author: str | None = None):
    return {
        book_id: book for book_id, book in Books.items() if author is None or book.author.lower() == author.lower()
    }