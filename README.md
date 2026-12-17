# Meine Grok-KI

Eine KI, die sich so ähnlich wie **Grok** (von xAI) verhält.

## Was ist drin?

- `system_prompt.txt` – Der komplette System-Prompt, der den Grok-Stil definiert
- `chat.py` – Ein fertiger Python-Chatbot (Konsolen-Version)
- `requirements.txt` – Abhängigkeiten

## Schnellstart

### 1. Abhängigkeiten installieren
```bash
pip install -r requirements.txt
```

### 2. API-Key setzen
Du brauchst einen API-Key von einem OpenAI-kompatiblen Anbieter:

- **xAI / Grok API** (empfohlen, am nächsten am Original): https://console.x.ai
- OpenAI
- Groq, Together, Fireworks, DeepSeek, etc.
- Oder lokal mit Ollama (siehe unten)

Erstelle eine Datei `.env`:
```env
OPENAI_API_KEY=dein-api-key-hier
OPENAI_BASE_URL=https://api.x.ai/v1   # für Grok
MODEL=grok-beta                       # oder grok-2, etc.
```

### 3. Chat starten
```bash
python chat.py
```

## Lokaler Betrieb mit Ollama (kostenlos)

1. Installiere [Ollama](https://ollama.com)
2. Ziehe ein starkes Modell, z.B.:
   ```bash
   ollama pull llama3.1
   # oder mistral, qwen2.5, etc.
   ```
3. In der `.env`:
   ```env
   OPENAI_API_KEY=ollama
   OPENAI_BASE_URL=http://localhost:11434/v1
   MODEL=llama3.1
   ```

## System-Prompt anpassen

Öffne einfach `system_prompt.txt` und ändere, was du willst.

---

Erstellt von Grok · xAI
