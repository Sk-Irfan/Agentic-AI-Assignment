# Agentic AI Assignment — 3 Working AI Agents

**Author:** Shaik.Irfan
**Roll Number:** 23F21A0545
**Course:** B.Tech Final Year — Agentic AI Assignment

This repository contains **3 working AI agents** built in **Python**, using the
**Google Gemini API** (free tier). Each agent understands what the user wants,
makes decisions, and responds intelligently — the core idea of *Agentic AI*.

> ✅ Bonus: every agent also runs in **offline demo mode** if no API key is set,
> so the code never crashes during evaluation.

---

## 🤖 The 3 Agents

| # | Agent | What it does | Idea from list |
|---|-------|--------------|----------------|
| 1 | **Smart Email Assistant** | Writes professional emails (job application, leave, meeting invite, complaint, follow-up) in a tone you choose, and lets you regenerate or change the tone. | Idea #1 |
| 2 | **Resume Review Agent** | Reads your resume + target job role and gives detailed, sectioned feedback with a score out of 10. | Idea #4 |
| 3 | **Interview Preparation Agent** | Runs a mock interview: asks questions one by one, scores each answer, and gives a final summary. | Idea #10 |

---

## 🛠️ How to Run (step by step)

### 1. Install Python
Download from https://www.python.org/downloads/ and during install
**tick "Add Python to PATH"**.

### 2. Download this project
Click the green **Code** button on GitHub → **Download ZIP**, then unzip it.
(Or `git clone <your-repo-url>`.)

### 3. Install the one required library
Open a terminal / command prompt **inside the project folder** and run:
```bash
pip install -r requirements.txt
```

### 4. (Recommended) Add a FREE Gemini API key
1. Go to https://aistudio.google.com/app/apikey and click **Create API key** (it's free).
2. Copy the key.
3. Rename the file `.env.example` to `.env`.
4. Open `.env` and replace the placeholder:
   ```
   GEMINI_API_KEY=your_real_key_here
   ```

> If you skip this step the agents still run in **offline demo mode**.

### 5. Run any agent
```bash
cd agents
python agent1_email_assistant.py
python agent2_resume_review.py
python agent3_interview_prep.py
```
Then just follow the on-screen menus. That's it! 🎉

---

## 📁 Project Structure
```
agentic-ai-assignment/
├── agents/
│   ├── ai_engine.py               # shared AI "brain" (used by all agents)
│   ├── agent1_email_assistant.py  # Agent 1
│   ├── agent2_resume_review.py    # Agent 2
│   ├── agent3_interview_prep.py   # Agent 3
│   └── resume.txt                 # sample resume for testing Agent 2
├── requirements.txt               # library to install
├── .env.example                   # template for your API key
├── .gitignore                     # keeps your real key private
└── README.md                      # this file
```

---

## 🧠 What makes these "agents"?
Each program:
1. **Takes a goal** from the user (write an email, review a resume, run an interview).
2. **Gathers the needed information** by asking questions.
3. **Uses an AI model to reason** and produce a useful result.
4. **Acts in a loop** — regenerating, giving feedback, or summarising — instead of
   just printing one fixed answer.

---

## ⚠️ Note
Keep your `.env` file private — it is already listed in `.gitignore` so your
API key will **not** be uploaded to GitHub.
