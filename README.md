Creat a new folder in VS code:
//python -m venv venv
//venv\Scripts\activate
//pip install fastapi uvicorn groq python-dotenv

Then create main.py nad .env
later : //uvicorn main:app --reload
this will open : http://127.0.0.1:8000/docs
test endpoint for generating text(inference server) and agent route

//I built a FastAPI inference server where /generate calls Groq’s hosted LPU-powered Llama model. 
On top of that I implemented a simple agent layer /agent that performs tool-calling for arithmetic and default-falls to the LLM. 
This meets the requirement of deploying an inference server and building an AI agent within 30 minutes.



