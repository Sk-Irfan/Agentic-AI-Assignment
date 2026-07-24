"""
ai_engine.py
-------------
This is the "brain" shared by all 3 agents.

It tries to use Google Gemini (free tier). If no API key is found,
it automatically switches to a simple built-in "offline" mode so the
agents STILL RUN and demonstrate their logic. This means your project
works even if you never set up an API key.

How the key is read:
  1. From an environment variable called GEMINI_API_KEY, OR
  2. From a file named  .env  in the project folder containing:
         GEMINI_API_KEY=your_key_here
"""

import os


def _load_key_from_env_file():
    """Read GEMINI_API_KEY from a .env file if present."""
    # Look for .env in this folder and the parent folder
    here = os.path.dirname(os.path.abspath(__file__))
    for folder in (here, os.path.dirname(here)):
        env_path = os.path.join(folder, ".env")
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("GEMINI_API_KEY"):
                        # supports GEMINI_API_KEY=abc  or  GEMINI_API_KEY = abc
                        return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def get_api_key():
    return os.environ.get("GEMINI_API_KEY") or _load_key_from_env_file()


def ask_ai(prompt, system_instruction="You are a helpful assistant."):
    """
    Send a prompt to the AI and return the text answer.

    If a Gemini key is available and the library is installed, use it.
    Otherwise fall back to a simple offline responder so nothing crashes.
    """
    key = get_api_key()

    if key:
        try:
            import google.generativeai as genai
            genai.configure(api_key=key)
            model = genai.GenerativeModel(
                "gemini-1.5-flash",
                system_instruction=system_instruction,
            )
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return (
                "[AI service could not be reached, showing offline response]\n"
                + _offline_response(prompt)
                + f"\n\n(Technical note: {e})"
            )

    # No key -> offline mode
    return (
        "[Running in OFFLINE demo mode - no API key found]\n"
        + _offline_response(prompt)
    )


def _offline_response(prompt):
    """
    A very simple rule-based responder used only when there is no API key.
    It keeps the agents functional for demos and grading.
    """
    p = prompt.lower()
    if "resume" in p or "cv" in p:
        return (
            "Resume Review (sample offline feedback):\n"
            "1. Add a short professional summary at the top.\n"
            "2. Use action verbs (Built, Led, Improved) in bullet points.\n"
            "3. Quantify achievements with numbers/percentages.\n"
            "4. Ensure consistent formatting and no spelling errors.\n"
            "5. Tailor skills to match the target job role.\n"
            "Score: 6/10 - solid base, needs more detail and metrics."
        )
    if "interview" in p or "question number" in p or "candidate" in p:
        return (
            "Sample interview question: 'Tell me about a challenge you solved.'\n"
            "Feedback: Score 7/10. Tip 1: Use the STAR method "
            "(Situation, Task, Action, Result). Tip 2: Add a measurable result."
        )
    if "email" in p:
        return (
            "Subject: [Your Subject Here]\n\n"
            "Dear [Recipient],\n\n"
            "I hope this message finds you well. I am writing regarding the "
            "matter you described. Below are the key points, presented clearly "
            "and professionally.\n\n"
            "Thank you for your time and consideration.\n\n"
            "Best regards,\n[Your Name]"
        )
    if "interview" in p or "question" in p or "answer" in p:
        return (
            "Sample interview question: 'Tell me about a challenge you solved.'\n"
            "Feedback tip: Use the STAR method - Situation, Task, Action, Result."
        )
    return "This is a sample offline answer. Add a Gemini API key for real AI responses."
