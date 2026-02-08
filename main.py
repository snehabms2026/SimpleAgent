from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

MODEL = "llama-3.1-8b-instant"

class PromptRequest(BaseModel):
    prompt: str

# -----------------------------
# Inference server endpoint
# -----------------------------

@app.post("/generate")
def generate_text(req: PromptRequest):
    completion = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": req.prompt}]
    )
    return {"response": completion.choices[0].message.content}


# -----------------------------
# Simple AI agent with a tool
# -----------------------------

def calculator(expr):
    try:
        return str(eval(expr))
    except:
        return "error"

def ai_agent(prompt):
    if "calculate" in prompt.lower():
        expr = prompt.lower().replace("calculate", "")
        return calculator(expr)
    
    completion = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content

@app.post("/agent")
def agent_route(req: PromptRequest):
    return {"response": ai_agent(req.prompt)}

