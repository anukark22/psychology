# Product Requirements Document — Psychology Specialist Chatbot

## Vision
A calm, empathetic, and psychologically literate AI chatbot that helps users explore topics in psychology — including stress, emotions, relationships, cognition, personality, and behavior — through natural conversation and optional image uploads. The bot is helpful by default, answers general informational questions with appropriate disclaimers, and refuses only genuinely harmful or out-of-scope requests.

## Target User
Adults seeking accessible, informative, and non-clinical psychological knowledge — students, curious individuals, and people reflecting on their mental wellbeing who want a knowledgeable conversational companion, not a therapist replacement.

## Must-Have Features

### 1. Topic-Specialized Chat
- The bot answers psychology-domain questions: anxiety, stress, emotions, relationships, attachment styles, personality, habits, cognition, motivation, and behavioral change.
- Responses are calm, empathetic, and informative with disclaimers where clinically relevant.
- The bot must be HELPFUL, not paranoid. It must answer general informational psychology questions — including well-established frameworks, common coping strategies, and widely accepted psychological concepts — with appropriate disclaimers.
- Refuse only: requests for clinical diagnosis, prescription-level medical advice, harmful or manipulative instructions, and clearly off-topic questions (finance, coding, sports, etc.).
- Do NOT refuse routine questions like "What is CBT?", "Why do I procrastinate?", or "What are the signs of burnout?"

### 2. Image Upload with Topic Verification
- Users may upload images relevant to psychology: emotion expression photos, therapy worksheets, CBT templates, mood journals, personality assessment charts, stress infographics, habit diagrams, cognitive process diagrams, and relationship communication visuals.
- The bot must verify image relevance before analyzing. Unrelated images (food, vehicles, coding screenshots, sports) receive a polite redirect message.
- Image analysis is handled via the `/vision` endpoint using Gemini's multimodal capability.

### 3. Empty Message Guard
- The Send button is disabled when the input field is empty or contains only whitespace.
- No empty API calls are ever made.

### 4. Markdown Rendering
- All bot responses are rendered as formatted HTML using marked.js.
- Bold (`**text**`), italics (`*text*`), and bullet lists must render visually — not as raw symbols.

### 5. Error Handling
- HTTP 429 (rate limit): one retry after 2 seconds, then a friendly "I'm busy right now, try again in a moment" message.
- HTTP 403 / PermissionDenied / GoogleAPIError: display the actual error message in chat to aid debugging (e.g. "API key is invalid or has no permissions for this project").
- Other exceptions: log server-side, show a generic "Something went wrong, please retry" message.

## Non-Goals
- No clinical diagnosis or treatment planning.
- No crisis intervention or emergency support (redirect to professionals).
- No medication or prescription advice.
- No persistent user accounts, authentication, or server-side conversation history storage.
- No redesign of the provided Stitch HTML UI — it is used exactly as exported.

## Success Criteria
- Bot answers at least 90% of in-domain psychology questions without unnecessary refusals.
- Image uploads correctly accepted or redirected based on topic relevance.
- Markdown renders properly in all assistant chat bubbles.
- Empty sends are blocked at the frontend without any API call being made.
- HTTP 429 and HTTP 403 / GoogleAPIError surface distinct, meaningful messages to the user.
- App runs locally on port 8000 with a single `.env` file for API key configuration.
