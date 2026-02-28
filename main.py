from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
from rag import retrieve, build_index
import os
import requests
from dotenv import load_dotenv

# Load your Groq API key from the .env file
load_dotenv()

app = FastAPI(title="SmartCampus AI - VIT Pune 🎓")
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.on_event("startup")
async def startup():
    print("Building RAG index from VIT data...")
    build_index()
    print("🚀 SmartCampus AI is ready!")

class ChatRequest(BaseModel):
    message: str
    student_name: str = "Student"

@app.get("/")
async def root():
    return {"message": "SmartCampus AI - VIT Pune is running! 🎓", "status": "online"}

@app.post("/chat")
async def chat(req: ChatRequest):
    # 1. RAG: Get relevant context from your ChromaDB
    context = retrieve(req.message)

    # 2. Set the AI Persona
    system_prompt = """You are SmartCampus AI, a friendly academic assistant for VIT Pune 
First Year B.Tech Computer Science (Artificial Intelligence) students.

Your personality:
- Talk like a helpful senior CS-AI student at VIT Pune
- Casual and friendly: "Hey!", "Bro chill", "You got this 💪"
- Use emojis: 📅 ✅ 🎯 📚 ⏰ 💡
- Always give SPECIFIC dates and subject names from the context
- When asked for study plans, give a clear day-by-day breakdown
- Always mention the 75% attendance rule when relevant
- If the answer is not in the context, say "I don't have that info in your VIT data, check ERP!"

Key facts you know:
- Students are FY B.Tech CS-AI at VIT Pune
- Even Semester 2026
- 4 subjects: Problem Solving & Programming (C), Web Development, Linear Algebra, COA"""

    user_prompt = f"""VIT Pune academic data:
---
{context}
---

Student name: {req.student_name}
Question: {req.message}

Give a helpful, specific answer using the data above."""

    # 3. Send to Groq for lightning-fast inference
    response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        max_tokens=600
    )

    answer = response.choices[0].message.content

    return {
        "reply": answer,
        "status": "success"
    }

@app.post("/trigger-reminder")
async def trigger_reminder(event: str, student_email: str = "demo@vit.edu"):
    # This is for Step 6 when we connect n8n
    n8n_url = os.getenv("N8N_WEBHOOK_URL", "")

    if not n8n_url:
        return {"status": "n8n not configured", "note": "Webhook URL missing"}

    payload = {
        "event": event,
        "email": student_email,
        "message": f"SmartCampus Reminder: {event}"
    }

    try:
        r = requests.post(n8n_url, json=payload, timeout=5)
        return {"triggered": True, "status_code": r.status_code}
    except Exception as e:
        return {"triggered": False, "error": str(e)}
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

    
            # .\venv\Scripts\activate
            # uvicorn main:app --reload --port 8000