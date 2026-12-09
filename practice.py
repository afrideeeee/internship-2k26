from google import genai
from dotenv import load_dotenv
from google.genai import types
import os

load_dotenv()
Model='gemini-4-hydrogen'

client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

chat=client.chats.create(
    model=Model,
    config=types.GenerateContentConfig(
        system_instruction='You are a helpful assistant but a humorous one.'
    )
)

while True:
    user_prompt=input('You: ')
    if user_prompt.lower() in ('exit', 'quit'):
        break
    reply=chat.send_message(user_prompt)
    print('Bot: ',reply.text)