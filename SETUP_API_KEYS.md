# 🔑 Setting Up API Keys for Event Planner

Your XAI account has no credits. Here are your options to get the app working:

## ⚡ Option 1: Together.ai (RECOMMENDED - Free & Easy)

1. **Sign up** at https://www.together.ai/
2. **Get your API key** from the dashboard
3. **Add to `.env`:**
   ```
   TOGETHER_API_KEY=your-key-here
   ```
4. **Restart the Streamlit app** (stop and run again)

Free tier includes enough credits for development!

---

## 2️⃣ Option 2: OpenAI (Reliable, Requires Payment)

1. **Sign up** at https://platform.openai.com
2. **Create API key** in Account → API Keys
3. **Add to `.env`:**
   ```
   OPENAI_API_KEY=sk-...
   ```
4. **Restart Streamlit**

Fast and reliable, but requires a paid account.

---

## 3️⃣ Option 3: Ollama (Local & Free)

Perfect if you don't want to use cloud APIs!

### Windows Setup:
1. **Download** from https://ollama.ai
2. **Install** and run the installer
3. **Open a new terminal** and run:
   ```powershell
   ollama serve
   ```
4. **In another terminal, pull a model:**
   ```powershell
   ollama pull mistral
   ```
5. **Your `.env` already has:**
   ```
   OLLAMA_BASE_URL=http://localhost:11434
   ```
6. **Restart Streamlit**

No API keys needed! Runs locally on your computer.

---

## Quick Test

After setting up your chosen option, try this in the chat:

```
Event Type: Tech Meetup
Budget: ₹50000
Timeline: 2 weeks
Request: "Plan a beginner-friendly tech meetup"
```

---

## Provider Comparison

| Provider | Cost | Speed | Quality | Setup |
|----------|------|-------|---------|-------|
| **Together.ai** | Free tier | ⚡ Fast | ⭐⭐⭐⭐ | 5 min |
| **OpenAI** | $ | ⚡⚡ Very fast | ⭐⭐⭐⭐⭐ | 5 min |
| **Ollama** | Free | ⏱️ Slower | ⭐⭐⭐ | 10 min |
| **XAI** | $ | ⚡ Fast | ⭐⭐⭐⭐ | Requires credits |

---

## Troubleshooting

**"RuntimeError: Grok API permission denied"**
- Your XAI account has no credits
- Follow Option 1 or 2 above

**"Cannot connect to Ollama"**
- Make sure you ran `ollama serve` in a terminal
- Check that Ollama is running on `http://localhost:11434`

**"API key not found"**
- Make sure your key is in the `.env` file (not `.env.example`)
- Restart Streamlit after editing `.env`
