# Build Tasks — Psychology Specialist Chatbot

1. **Create the project folder, `.env`, and `requirements.txt`.**
   Add `.env` containing `GEMINI_API_KEY=your_key_here` and `requirements.txt` with `fastapi`, `uvicorn`, `google-generativeai`, `python-dotenv`, and `python-multipart`. Run `pip install -r requirements.txt`.

2. **Initialize `main.py` with FastAPI, CORS, and the Gemini client.**
   Load `GEMINI_API_KEY` from `.env` using `python-dotenv`, initialize the `google-generativeai` client, and add CORS middleware to allow local frontend requests.

3. **Serve `code.html` at `GET /`.**
   Use FastAPI's `FileResponse` to return `code.html` when the root path is requested, so the entire app is accessible at `http://localhost:8000`.

4. **Build the `/chat` POST endpoint.**
   Accept JSON with `message` (string) and `history` (list of role/content dicts), pass both to `gemini-2.5-flash-lite` along with the psychology system instruction, and return `{ "reply": string }`.

5. **Build the `/vision` POST endpoint.**
   Accept `multipart/form-data` with an image file and an optional text `prompt`, encode the image bytes as base64, prepend a psychology topic-verification instruction, send as a multimodal request to `gemini-2.5-flash-lite`, and return `{ "reply": string }`.

6. **Implement distinct error handling in both endpoints.**
   For HTTP 429: catch the error, wait 2 seconds with `asyncio.sleep(2)`, retry once, and if still failing return `{ "reply": "I'm a bit busy right now — please try again in a moment." }`. For HTTP 403, `PermissionDenied`, or any `GoogleAPIError`: return the actual exception message in the reply (e.g. `"API key is invalid or has no permissions for this project"`) — do NOT merge this into the generic busy message. For all other exceptions: log them and return `{ "reply": "Something went wrong — please retry." }`.

7. **Remove all placeholder and demo content from `code.html`.**
   Delete every hardcoded sample message, fake assistant reply, demo conversation history, and placeholder string from the JS so the chat area initializes empty and only displays real Gemini responses.

8. **Wire the Send button to `POST /chat`.**
   On send, POST the current input text and the running in-memory history array to `/chat` as JSON, append both the user message and the returned reply as chat bubbles in the UI, and push both turns into the history array for multi-turn context.

9. **Wire the image upload button to `POST /vision`.**
   On file selection, display a thumbnail preview in the input area; on send, POST the image and any accompanying text to `/vision` as `multipart/form-data` and append the assistant's reply as a chat bubble.

10. **Add the empty-send guard.**
    Attach an `input` event listener to the text field that disables the Send button whenever the trimmed value is empty, and re-enables it as soon as valid text is present — ensuring no empty API calls are ever triggered.

11. **Integrate `marked.js` for Markdown rendering.**
    Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` to the `<head>` of `code.html`. For every assistant bubble, set content via `bubble.innerHTML = marked.parse(reply)` so `**bold**`, `*italic*`, and bullet lists render as formatted HTML instead of raw symbols.

12. **Add a typing indicator while awaiting responses.**
    Immediately after the user sends a message, insert an animated three-dot indicator in the assistant bubble position; remove it and replace with the real reply once the API response arrives.

13. **Write the psychology system instruction in `main.py`.**
    The system prompt must define the bot as a calm, empathetic Psychology Specialist, explicitly allow helpful answers to general domain questions with appropriate disclaimers, and refuse only clinical diagnosis, prescription-level advice, harmful instructions, and off-topic asks.

14. **Run end-to-end verification.**
    Start with `uvicorn main:app --reload --port 8000`, open `http://localhost:8000`, and confirm: psychology questions get helpful answers, off-topic questions are redirected, image uploads are topic-verified, empty sends are blocked, Markdown renders correctly, a 429 shows the friendly retry message, and a bad API key shows the actual error string.
