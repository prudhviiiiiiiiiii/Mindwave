# 🧠 MindWave — Emotionally Intelligent Chatbot

MindWave is an AI-powered mental health support chatbot that provides empathetic, emotionally intelligent conversations. Built with Python (Flask) on the backend and a modern HTML/CSS/JS frontend, it uses the Groq LLaMA model for fast, compassionate responses.

---

## ✨ Features

- **Empathetic AI Responses** — Powered by LLaMA 3 via Groq's LPU inference engine
- **Sensitive Topic Detection** — Automatically detects distress signals and responds with enhanced compassion
- **Multilingual Support** — Supports English, Spanish, French, German, Italian, Japanese, Chinese, and Hindi
- **Conversation Memory** — Maintains context across the last 5 exchanges
- **Feedback System** — Users can rate their experience and leave comments
- **Clean Modern UI** — Dark-themed, responsive interface with smooth animations

---

## 🗂 Project Structure

```
mindwave/
├── backend/
│   ├── app.py              # Flask API server
│   ├── chatbot.py          # Chatbot logic (LLM + memory + sensitive topic handling)
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variable template
├── frontend/
│   └── index.html          # Full single-page frontend
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- A [Groq API key](https://console.groq.com/) (free tier available)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/mindwave.git
cd mindwave
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and add your Groq API key:

```
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Start the Flask server

```bash
python app.py
```

The API will run at `http://localhost:5000`.

### 5. Open the frontend

Open `frontend/index.html` directly in your browser — no build step required.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat/new` | Start a new chat session |
| `POST` | `/api/chat/message` | Send a message and get a response |
| `POST` | `/api/chat/language` | Change the response language |
| `POST` | `/api/chat/feedback` | Submit user feedback |
| `GET` | `/api/health` | Health check |

### Example: Send a Message

```bash
curl -X POST http://localhost:5000/api/chat/message \
  -H "Content-Type: application/json" \
  -d '{"chatId": "abc123", "message": "I am feeling anxious today"}'
```

**Response:**
```json
{
  "response": "I'm really sorry you're feeling anxious. Would you like to talk about what's been on your mind?"
}
```

---

## 🧠 How It Works

1. **User sends a message** via the frontend
2. **Flask API** receives the message at `/api/chat/message`
3. **`is_sensitive()`** checks if the message matches any distress keywords
   - If **sensitive** → uses `SENSITIVE_PROMPT` for an empathetic, crisis-aware response
   - If **normal** → uses the standard conversational prompt with chat history
4. **LLaMA 3 via Groq** generates the response with low latency
5. **Response is returned** and displayed in the chat UI

---

## 🌍 Supported Languages

| Code | Language |
|------|----------|
| `en` | English |
| `es` | Spanish |
| `fr` | French |
| `de` | German |
| `it` | Italian |
| `ja` | Japanese |
| `zh` | Chinese |
| `hi` | Hindi |

---

## 📚 References

1. T. B. Brown, et al. (2020). *Language Models are Few-Shot Learners*. NeurIPS.
2. A. Vaswani, et al. (2017). *Attention is All You Need*. NeurIPS.
3. D. L. Chen, et al. (2021). *Applying AI Chatbots for Mental Health Support*. Journal of AI Research.
4. M. McTear (2020). *Conversational AI: Dialogue Systems, Conversational Agents, and Chatbots*. Springer.
5. MetaAI (2024). *LLaMA 3: Open-Weight Language Models*. https://ai.meta.com/llama/
6. Groq Inc. (2024). *Groq LPU Inference Engine and API*. https://groq.com

---

## ⚠️ Disclaimer

MindWave is a supportive AI tool, not a substitute for professional mental health care. If you are in crisis, please reach out to a trusted friend, family member, counselor, or therapist in your area.

---

## 📄 License

MIT License — feel free to use, modify, and distribute.
