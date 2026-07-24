# 🚀 Beginner's Complete Guide — From Zero to Submitted

**You said you're a total beginner. This guide assumes you know nothing.
Follow it top to bottom and you WILL finish the assignment. Take it slow.**

---

## 📌 PART 0 — What is this assignment really asking?

Your teacher wants you to:
1. Build **at least 3 "AI Agents"** (an AI Agent = a small program that uses AI to
   do a helpful task on its own).
2. Put the **code + a README file** on **GitHub** (a free website to store code).
3. **Submit the GitHub link before Sunday.**

**Good news:** I already built the 3 agents for you. You mainly need to
**run them once to confirm they work**, then **upload them to GitHub**.

The 3 agents I chose from your list:
- **Agent 1 – Smart Email Assistant** (idea #1)
- **Agent 2 – Resume Review Agent** (idea #4)
- **Agent 3 – Interview Preparation Agent** (idea #10)

---

## 📌 PART 1 — Install Python (10 minutes)

1. Go to **https://www.python.org/downloads/**
2. Click the big yellow **Download Python** button.
3. Open the downloaded file.
4. **VERY IMPORTANT:** on the first screen, tick the box
   **"Add Python to PATH"**, then click **Install Now**.
5. To check it worked, open **Command Prompt** (Windows) or **Terminal** (Mac)
   and type:
   ```
   python --version
   ```
   If you see something like `Python 3.12.x`, you're done. ✅
   (On Mac, if `python` doesn't work, try `python3`.)

---

## 📌 PART 2 — Get the project files onto your computer

The files are in a folder called **`agentic-ai-assignment`**. Download it / copy it
somewhere easy like your Desktop.

Inside it you'll see: `agents` folder, `README.md`, `requirements.txt`, etc.

---

## 📌 PART 3 — Open a terminal inside the project folder

**Windows (easiest way):**
- Open the `agentic-ai-assignment` folder.
- Click the address bar at the top, type `cmd`, press Enter.
  A black window opens — that's your terminal, already in the right folder.

**Mac:**
- Open Terminal, type `cd ` (with a space), then drag the folder into the window,
  then press Enter.

---

## 📌 PART 4 — Install the one library needed

In that terminal, type:
```
pip install -r requirements.txt
```
Wait for it to finish. (If `pip` doesn't work, try `pip3`.)

---

## 📌 PART 5 — Get a FREE AI key (recommended, ~3 min)

This makes the agents give REAL smart answers instead of sample ones.

1. Go to **https://aistudio.google.com/app/apikey**
2. Sign in with any Google account.
3. Click **Create API key** → copy the long text it gives you.
4. In the project folder, find the file **`.env.example`**.
5. **Rename it** to just **`.env`** (delete the `.example` part).
6. Open `.env` with Notepad and change it to:
   ```
   GEMINI_API_KEY=paste_the_long_key_here
   ```
7. Save the file.

> 🔒 Don't worry — this key stays private and will NOT be uploaded to GitHub.
> If you can't get a key, it's OK — the agents still run in "demo mode".

---

## 📌 PART 6 — Run each agent and test it

In the terminal:
```
cd agents
python agent1_email_assistant.py
```
Answer the questions it asks. You'll get an email! Type `1` to finish.

Do the same for the other two:
```
python agent2_resume_review.py
python agent3_interview_prep.py
```

👉 **Take a screenshot of each one working** — useful proof for your teacher.

If all 3 run and show output, **your assignment is basically DONE.** 🎉

---

## 📌 PART 7 — Upload to GitHub (the submission part)

### Step A — Make a GitHub account
Go to **https://github.com/** → **Sign up** (free). Verify your email.

### Step B — Create a new repository
1. Click the **+** at the top-right → **New repository**.
2. **Repository name:** `agentic-ai-assignment`
3. Set it to **Public**.
4. Do NOT tick "Add a README" (we already have one).
5. Click **Create repository**.

### Step C — Upload your files (no commands needed!)
1. On the new empty repo page, click the link **"uploading an existing file"**.
2. Open your `agentic-ai-assignment` folder on your computer.
3. **Select ALL files and the `agents` folder**, and **drag them** into the
   GitHub upload area.
   - ⚠️ Do NOT upload your `.env` file (the one with your key). Upload
     `.env.example` only. (Our `.gitignore` helps prevent this automatically
     if you use git commands, but with drag-and-drop, just skip `.env` manually.)
4. Scroll down, click the green **Commit changes** button.

### Step D — Get your submission link
The link at the top of the browser is your repository URL. It looks like:
```
https://github.com/YOUR-USERNAME/agentic-ai-assignment
```
**That is the link you submit before Sunday.** ✅

---

## 📌 PART 8 — Before you submit, check this list

- [ ] All 3 agents run without errors
- [ ] `README.md` shows nicely on your GitHub repo page
- [ ] You put your **name and roll number** at the top of `README.md`
- [ ] Your `.env` (real key) is **NOT** on GitHub
- [ ] Repo is **Public** so the teacher can open it
- [ ] You submitted the link **before Sunday** (today is Fri, 25 Jul 2026 area —
      Sunday is 26 Jul 2026, so submit by then!)

---

## ❓ Common problems & fixes

| Problem | Fix |
|---------|-----|
| `python` not recognised | Reinstall Python and TICK "Add to PATH". Or use `python3`. |
| `pip not recognised` | Try `pip3`, or `python -m pip install -r requirements.txt`. |
| Agent says "OFFLINE demo mode" | That's fine — but for real answers, add your Gemini key (Part 5). |
| "No module named google" | Run `pip install -r requirements.txt` again inside the folder. |
| Key not working | Make sure the file is named exactly `.env` (not `.env.txt`). |

---

## 💡 Want to score higher?
- Add **your name/roll number** to the README (looks professional).
- Add **screenshots** of the agents working into the README.
- Try building a **4th agent** — easy ones from the list: File Organizer (#18)
  or Recipe Generator (#16). Ask me and I'll build it too!

**You've got this. 🙌**
