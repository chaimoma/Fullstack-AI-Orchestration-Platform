from dotenv import load_dotenv
from fastapi import FastAPI,Depends, HTTPException
from .database import Base , engine,get_db,User
from sqlalchemy.orm import Session
from .auth import get_password_hash, verify_password, create_access_token, get_current_user
from pydantic import BaseModel
import os
import requests
from google import genai
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

load_dotenv()
client=genai.Client(api_key=os.environ["GEMINI_TOKEN"])
HF_TOKEN=os.environ["HF_TOKEN"]
Base.metadata.create_all(bind=engine)
DbDep=Depends(get_db)

class UserBase(BaseModel):
     username:str
     password:str

class Token(BaseModel):
     access_token:str
     token_type:str

class analyse(BaseModel):
    text:str


@app.post("/register")
async def register_user(user: UserBase, db:Session=DbDep):
     db_user = db.query(User).filter(User.username == user.username).first()
     if db_user:
        raise HTTPException(status_code=400,detail="Username already registered")       
     hashed = get_password_hash(user.password)
     new_user=User(username=user.username,password_hash=hashed)
     db.add(new_user)
     db.commit()
     db.refresh(new_user)  
     return {"message":"user registered successfully"}


@app.post("/login")
async def login(user:UserBase,db: Session=DbDep):
     db_user=db.query(User).filter(User.username==user.username).first()
     if not db_user or not verify_password(user.password,db_user.password_hash):
        raise HTTPException(status_code=400,detail="Invalid username or password")
     token=create_access_token({"sub":db_user.username})
     return {"access_token": token, "token_type": "bearer"}


@app.post("/analyse")
async def analyse(request:analyse, current_user=Depends(get_current_user)):
     text=request.text

     # ---- HUGGINGFACE ----
     API_URL = "https://router.huggingface.co/hf-inference/models/facebook/bart-large-mnli"
     headers = { "Authorization": f"Bearer {os.environ['HF_TOKEN']}"}

     payload = {
         "inputs": text,
         "parameters": {
             "candidate_labels": ["Finance", "RH", "IT", "Operations"]
         }
     }

     hf_response = requests.post(API_URL, headers=headers, json=payload)
     hf_data = hf_response.json()
    
     category = hf_data[0]['label']
     score = hf_data[0]['score']
     
     # ---- GEMINI ----
     try:
          gem_resp = client.models.generate_content(
               model="gemini-2.5-flash",
               contents=f"""
               You must return ONLY a JSON object with the following fields:
               - category
               - score
               - summary
               - tone

               Rules:
               - "summary" must be a plain text summary in 3 lines maximum, with NO markdown, NO titles, NO labels, NO asterisks, and NO explanations.
               - "tone" must be: positive, neutral, or negative.
               - "score" is an arbitrary confidence score between 0 and 1.
               - No extra fields, no comments, no prose outside the JSON.

               Text to analyze: {text}
               Category: {category}
               """
          )

          # ---- Clean the response from Markdown fences if present ----
          import json
          raw_text = gem_resp.text.strip()
          if raw_text.startswith("```"):
               raw_text = "\n".join(raw_text.split("\n")[1:-1])
          gem_data = json.loads(raw_text)
          summary = gem_data.get("summary", "")
          tone = gem_data.get("tone", "neutral")

     except Exception:
          summary = "Error: Gemini service unavailable."
          tone = "neutral"

     return {
          "category": category,
          "score": score,
          "summary": summary,
          "tone": tone
     }
