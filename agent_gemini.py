from openai import OpenAI
import os, requests, json

# ---------- 1. THE BRAIN (Gemini, free tier) ----------
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
YEP_KEY = os.getenv("YEPAPI_KEY")   # used ONLY for the transcript tool
if not GEMINI_KEY or not YEP_KEY:
    raise SystemExit("Set both GEMINI_API_KEY and YEPAPI_KEY first.")

client = OpenAI(
    api_key=GEMINI_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
MODEL = "gemini-3.5-flash-lite"
print("Brain:", client.base_url, "| Model:", MODEL)   # proves which brain is running

# ---------- 2. THE TOOL (YepAPI) ----------
def get_transcript(video_id):
    r = requests.post(
        "https://api.yepapi.com/v1/youtube/transcript",
        headers={"x-api-key": YEP_KEY},
        json={"id": video_id},
    )
    try:
        data = r.json()["data"]["transcript"]
        return " ".join(p["text"] for p in data)
    except Exception:
        return f"Could not get transcript. Server said: {r.text[:300]}"

tools = [{
    "type": "function",
    "function": {
        "name": "get_transcript",
        "description": "Get what is said in a YouTube video",
        "parameters": {
            "type": "object",
            "properties": {"video_id": {"type": "string"}},
            "required": ["video_id"],
        },
    },
}]

# ---------- 3. THE LOOP ----------
messages = []

while True:
    user = input("You: ")
    if user == "exit":
        break
    messages.append({"role": "user", "content": user})

    while True:
        try:
            reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tools).choices[0].message
        except Exception as e:
            print("ERROR:", e)
            break
        messages.append(reply)

        if not reply.tool_calls:
            print("Agent:", reply.content)
            break

        for call in reply.tool_calls:
            args = json.loads(call.function.arguments)
            print("[tool] get_transcript", args)
            messages.append({
                "role": "tool",
                "name": "get_transcript",
                "tool_call_id": call.id,
                "content": get_transcript(**args),
            })