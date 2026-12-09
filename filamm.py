from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

chat = client.chats.create(
    model='gemini-4-hydrogen',
    config=types.GenerateContentConfig(
        system_instruction='You are a helpful assistant, but a humorous one.'
    ),
)

while True:
    user = input('You: ')
    if user.lower() in ('quit', 'exit'):
        break
    reply = chat.send_message(user)
    print('Bot:', reply.text)