from ollama import Client
from src.data import fetch_tasks
import pprint


### DATA AND PROMPT PREP ###

data = fetch_tasks(project_ids=[23405], limit=2)
pprint.pprint(data)

with open('prompt1.txt', 'r') as f:
    prompt = f.read()
    text = prompt.format(data=data)


### AI Prompting ###
client = Client(host="http://localhost:11434")

messages = [
    {"role": "system", "content": "pretend you are a project management expert who works in Odoo"},
    {"role": "user", "content": text},
]
for part in client.chat('deepseek-r1:1.5b', messages=messages, stream=True, think=False):
    print(part.message.content, end='', flush=True)

print("")
