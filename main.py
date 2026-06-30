from fastapi import FastAPI # FAST API IS THE CLASS
from pydantic import BaseModel #base model is a calss and pyd is tthe library it is use for validation
import google.generativeai as genai
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware



app= FastAPI()
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],            # List of allowed origins
    allow_credentials=True,           # Allow cookies and authentication headers
    allow_methods=["*"],              # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],              # Allow all request headers
)

class promptRequest(BaseModel):
    prompt:str
@app.post("/generate")
def generate_response(request: promptRequest): # req is converted to dictnory #for authitication we create the class req it is the object of calass prompt req
    response = model.generate_content(request.prompt)
    return{
        "response":response.text
    }



