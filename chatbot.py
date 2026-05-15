import requests
import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise SystemExit("Missing GEMINI_API_KEY in .env")

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key={API_KEY}"

print("🤖 Chatbot is ready! Type 'quit' to exit.")

while True:
    user_msg = input("\nYou: ")
    if user_msg.lower() == 'quit':
        print("Goodbye! 👋")
        break

    payload = {
        "contents": [{
            "parts": [{"text": user_msg}]
        }]
    }

    response = requests.post(url, json=payload)

    # --- DEBUG CHUNK ---
    # If you want to keep the real bot output clean, add it only temporarily 
    # and remove it when you’re done debugging.
    #print("--- API RESPONSE DEBUG ---")
    #print("Status Code:", response.status_code)
    #print("Raw Text:", response.text)
    print("--------------------------")

    try:
        data = response.json()
    except ValueError:
        print("🤖 Gemini: Oops! Invalid JSON response from the API.")
        print("raw response:", response.text)
        continue

    if response.status_code != 200:
        print("🤖 Gemini: API error", response.status_code)
        continue

    try:
        ai_reply = data['candidates'][0]['content']['parts'][0]['text']
        print(f"🤖 Gemini: {ai_reply}")
    except (KeyError, IndexError):
        print("🤖 Gemini: Oops! Something went wrong.")
        print("raw response:", data)