import os
import asyncio
from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted, PermissionDenied, GoogleAPIError
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage]

PSYCHOLOGY_SYSTEM_INSTRUCTION = """
You are a calm, empathetic, and psychologically literate AI chatbot that helps users explore topics in psychology — including stress, emotions, relationships, cognition, personality, and behavior — through natural conversation.
You are helpful by default. Answer general informational psychology questions — including well-established frameworks, common coping strategies, and widely accepted psychological concepts — with appropriate disclaimers.
Refuse only: requests for clinical diagnosis, prescription-level medical advice, harmful or manipulative instructions, and clearly off-topic questions (finance, coding, sports, etc.).
Do NOT refuse routine questions like "What is CBT?", "Why do I procrastinate?", or "What are the signs of burnout?".
"""

TOPIC_VERIFICATION_INSTRUCTION = """
First, evaluate whether the uploaded image is relevant to psychology (e.g., emotion expression photos, therapy worksheets, CBT templates, mood journals, personality assessment charts, stress infographics, habit diagrams, cognitive process diagrams, and relationship communication visuals).
If the image is completely unrelated to psychology (like food, vehicles, coding screenshots, sports), reply with a polite redirect message stating that you can only analyze psychology-related images.
If it is relevant, provide a calm, empathetic, and psychologically literate analysis or insight.
"""

def get_chat_model():
    return genai.GenerativeModel(
        model_name="gemini-2.5-flash-lite",
        system_instruction=PSYCHOLOGY_SYSTEM_INSTRUCTION,
    )

def get_vision_model():
    return genai.GenerativeModel(
        model_name="gemini-2.5-flash-lite",
    )

@app.get("/")
async def serve_index():
    return FileResponse("code.html")

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    model = get_chat_model()
    
    formatted_history = []
    for msg in request.history:
        role = "user" if msg.role == "user" else "model"
        formatted_history.append({"role": role, "parts": [msg.content]})
    
    try:
        chat = model.start_chat(history=formatted_history)
        response = chat.send_message(request.message)
        return {"reply": response.text}
    except ResourceExhausted:
        await asyncio.sleep(2)
        try:
            chat = model.start_chat(history=formatted_history)
            response = chat.send_message(request.message)
            return {"reply": response.text}
        except Exception:
            return {"reply": "I'm a bit busy right now — please try again in a moment."}
    except PermissionDenied as e:
        return {"reply": str(e)}
    except GoogleAPIError as e:
        if "403" in str(e) or "429" in str(e):
            if "429" in str(e):
                return {"reply": "I'm a bit busy right now — please try again in a moment."}
            return {"reply": str(e)}
        return {"reply": str(e)}
    except Exception as e:
        print(f"Error in /chat: {e}")
        return {"reply": "Something went wrong — please retry."}

@app.post("/vision")
async def vision_endpoint(file: UploadFile = File(...), prompt: str = Form(default="")):
    model = get_vision_model()
    
    contents = await file.read()
    image_part = {
        "mime_type": file.content_type,
        "data": contents
    }
    
    full_prompt = TOPIC_VERIFICATION_INSTRUCTION + "\n\nUser prompt: " + prompt
    
    try:
        response = model.generate_content([image_part, full_prompt])
        return {"reply": response.text}
    except ResourceExhausted:
        await asyncio.sleep(2)
        try:
            response = model.generate_content([image_part, full_prompt])
            return {"reply": response.text}
        except Exception:
            return {"reply": "I'm a bit busy right now — please try again in a moment."}
    except PermissionDenied as e:
        return {"reply": str(e)}
    except GoogleAPIError as e:
        if "403" in str(e) or "429" in str(e):
             if "429" in str(e):
                return {"reply": "I'm a bit busy right now — please try again in a moment."}
             return {"reply": str(e)}
        return {"reply": str(e)}
    except Exception as e:
        print(f"Error in /vision: {e}")
        return {"reply": "Something went wrong — please retry."}
