# Meine Grok-KI

Eine KI im Stil von **Grok** (xAI) – jetzt auch direkt im Browser nutzbar wie ChatGPT.

## Zwei Möglichkeiten

### 1. Browser-Version (empfohlen – wie ChatGPT)

Einfach die Datei **`index.html`** im Browser öffnen.

1. Gehe ins Repository: https://github.com/vmdv2fg2rr-ai/meine-grok-ki
2. Klicke auf `index.html`
3. Klicke auf den Button **Raw**
4. Rechtsklick → „Speichern unter…“ und speichere die Datei
5. Doppelklick auf die gespeicherte `index.html` → sie öffnet sich im Browser

Oder noch einfacher:
- Lade das ganze Repo als ZIP herunter
- Öffne die `index.html` einfach per Doppelklick

**Einstellungen:**
- Klicke oben rechts auf ⚙️
- Trage deinen API-Key ein
- Fertig. Der Key bleibt nur in deinem Browser (localStorage).

### 2. Python-Konsolen-Version

```bash
pip install -r requirements.txt
cp .env.example .env   # dann Key eintragen
python chat.py
```

## API-Key Möglichkeiten

| Anbieter          | Base URL                        | Modell-Beispiel     |
|-------------------|---------------------------------|---------------------|
| xAI / Grok        | `https://api.x.ai/v1`           | `grok-beta`         |
| OpenAI            | `https://api.openai.com/v1`     | `gpt-4o`            |
| Groq              | `https://api.groq.com/openai/v1`| `llama-3.3-70b`     |
| Ollama (lokal)    | `http://localhost:11434/v1`     | `llama3.1`          |

Für Ollama: API-Key einfach auf `ollama` setzen.

---

Erstellt von Grok · xAI
