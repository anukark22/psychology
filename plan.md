# Implementation Plan — Psychology Specialist Chatbot

## Stack
- **Backend:** FastAPI (Python)
- **Frontend:** Vanilla JS — use `code.html` exactly as exported from Google Stitch; do NOT redesign or restructure it
- **AI Model:** `gemini-2.5-flash-lite` via `google-generativeai` Python SDK
- **API Key:** `GEMINI_API_KEY` loaded from a `.env` file using `python-dotenv`
- **Markdown Rendering:** `marked.js` via CDN, integrated into `code.html`

---

## Project Structure
```
project/
├── main.py           # FastAPI application
├── .env              # GEMINI_API_KEY=your_key_here
├── requirements.txt  # Python dependencies
└── code.html         # Stitch UI export (served at GET /)
```

---

## Components — Build Order

### 1. Environment Setup
- Create `.env` with `GEMINI_API_KEY=...`
- Create `requirements.txt`:
  ```
  fastapi
  uvicorn
  google-generativeai
  python-dotenv
  python-multipart
  ```

### 2. FastAPI App Skeleton (`main.py`)
- Load `GEMINI_API_KEY` from `.env` using `python-dotenv`
- Initialize the `google-generativeai` client with the key
- Serve `code.html` at `GET /` using `FileResponse`
- Add CORS middleware to allow requests from the same origin during local development

### 3. `/chat` POST Endpoint
- Accepts JSON: `{ "message": string, "history": [ { "role": string, "content": string }, ... ] }`
- Builds the psychology system instruction (helpful, empathetic, with disclaimers where relevant)
- Sends to `gemini-2.5-flash-lite` with full conversation history for multi-turn context
- Returns JSON: `{ "reply": string }`
- Error handling:
  - **429:** retry once after `asyncio.sleep(2)`; if still failing, return friendly rate-limit message
  - **403 / PermissionDenied / GoogleAPIError:** return the actual error string in the reply field
  - **Other:** log exception, return generic error message

### 4. `/vision` POST Endpoint
- Accepts `multipart/form-data`: one image file + optional `prompt` text field
- Reads image bytes and encodes as base64 for Gemini multimodal input
- Prepends topic-verification instruction: evaluate whether the image is psychology-related before analyzing
- Sends to `gemini-2.5-flash-lite` with image part + text prompt
- Returns JSON: `{ "reply": string }`
- Same error handling as `/chat`

### 5. Frontend Integration in `code.html`
- **Remove** all demo data, placeholder messages, hardcoded sample replies, and fake conversation history from the HTML/JS
- Wire the Send button to `POST /chat` with the current message and the running in-memory history array
- Wire the image upload button to `POST /vision` with the selected file and any accompanying text as `multipart/form-data`
- **Empty send guard:** disable the Send button when the input field is empty or whitespace-only; re-enable on valid input
- **Markdown rendering:** add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` in the `<head>`; set all assistant bubble content via `element.innerHTML = marked.parse(reply)` — never use `.textContent` for bot replies
- Show a typing indicator (animated dots) while awaiting API response; remove it on reply
- Maintain an in-memory JS array of `{ role, content }` objects and send it with every `/chat` request for multi-turn context

### 6. System Instruction (in `main.py`)
The system prompt passed to Gemini must:
- Define the bot as a calm, empathetic Psychology Specialist
- Explicitly permit general informational answers with disclaimers (not paranoid refusals)
- Refuse only: clinical diagnosis, prescription-level medical advice, harmful/manipulative instructions, off-topic questions
- For image analysis: first verify topic relevance, then provide psychological insight if relevant

### 7. Run & Verify
- Start: `uvicorn main:app --reload --port 8000`
- Open `http://localhost:8000`
- Verify: in-domain question → helpful answer with disclaimer; off-topic → polite redirect; image upload → topic verification; empty send → button stays disabled; `**bold**` → renders as **bold**; bad API key → shows actual error

---

## Key Constraints
- Free tier: 15 RPM, 1000 RPD, 1M token context, multimodal supported
- Model string: `gemini-2.5-flash-lite`
- Conversation history is maintained in the frontend JS array — no server-side session storage
- Do not alter the visual design or structure of `code.html`
