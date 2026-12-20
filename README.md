# 🎬 YouTube Summarizer Agent

An AI agent built in Python. Paste a YouTube link, and the agent fetches what is said in the video and writes a summary. You can then ask follow-up questions, and it remembers the conversation.

**Live demo:** _add your Streamlit link here_

![screenshot](screenshot.png)
_Add a screenshot of your app here._

## How it works

An agent has three parts:

| Part | In this project |
|---|---|
| Brain | Gemini model, called through the OpenAI-compatible endpoint |
| Tool | `get_transcript`, which calls the YepAPI YouTube Transcript API |
| Loop | Keeps asking the brain until it gives a final answer (maximum 5 steps) |

Flow: user message → saved in `messages` (memory) → brain decides → if it needs the transcript, the tool runs and the result goes back to the brain → final answer is shown.

## Tech stack

- Python, `openai` library (tool / function calling), `requests`
- Streamlit for the web interface
- Deployed on Streamlit Community Cloud

## Run locally

```bash
pip install -r requirements.txt
```

Set your keys (never put keys in the code):

```bash
# Windows PowerShell
$env:GEMINI_API_KEY="your_key"
$env:YEPAPI_KEY="your_key"
python -m streamlit run app.py
```

## Safety features

- API keys are read from environment variables or Streamlit secrets, never stored in the repository
- Optional password (`APP_PASSWORD`) to protect free credits
- Limit of 15 questions per session and 5 tool steps per question
- Transcript capped at 30,000 characters

## Limitations

- Works only on videos that have captions; it reads words, not visuals
- Very long videos are cut off at 30,000 characters
- Memory lasts only for the browser session
- Depends on free-tier limits and on the transcript API credit

## What I learned

API keys and environment variables, JSON and HTTP requests, tool (function) calling, building an agent loop, and deploying a Python app.