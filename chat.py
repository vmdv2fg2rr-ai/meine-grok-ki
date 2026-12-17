#!/usr/bin/env python3
"""
Einfacher Grok-Style Chatbot
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# .env laden
load_dotenv()

# Konfiguration
API_KEY = os.getenv("OPENAI_API_KEY", "")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.x.ai/v1")
MODEL = os.getenv("MODEL", "grok-beta")

# System-Prompt laden
PROMPT_PATH = Path(__file__).parent / "system_prompt.txt"
SYSTEM_PROMPT = PROMPT_PATH.read_text(encoding="utf-8").strip()

if not API_KEY:
    print("⚠️  Kein OPENAI_API_KEY gefunden.")
    print("Erstelle eine .env Datei mit deinem API-Key.")
    print("Beispiel siehe README.md")
    exit(1)

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

print("=" * 50)
print("  Grok-Style KI gestartet")
print("  Tippe 'exit' oder 'quit' zum Beenden")
print("=" * 50)
print()

while True:
    try:
        user_input = input("Du: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nTschüss!")
        break

    if not user_input:
        continue

    if user_input.lower() in ("exit", "quit", "q", "bye"):
        print("Tschüss!")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7,
        )
        reply = response.choices[0].message.content
        print(f"\nGrok: {reply}\n")
        messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        print(f"\n❌ Fehler: {e}\n")
        # Letzte User-Nachricht wieder entfernen, damit man es erneut versuchen kann
        messages.pop()
