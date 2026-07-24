"""
Agent 2: Resume Review Agent  (PDF idea #4)
-------------------------------------------
An AI agent that reads your resume (pasted text OR a .txt file),
plus your target job role, and gives detailed, constructive feedback:
missing sections, weak descriptions, grammar/formatting issues, and
suggestions to better showcase your skills for that role.

Run it with:   python agent2_resume_review.py
"""

import os
from ai_engine import ask_ai

SYSTEM = (
    "You are an expert career coach and professional resume reviewer. "
    "You give honest, specific, and encouraging feedback. "
    "Always organise feedback into clear numbered sections."
)


def get_resume_text():
    print("How do you want to give your resume?")
    print("  1. Paste the text here")
    print("  2. Read from a file (e.g. resume.txt)")
    choice = input("Choose (1-2): ").strip()

    if choice == "2":
        path = input("Enter file path (e.g. resume.txt): ").strip()
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        print("File not found. Falling back to paste mode.")

    print("\nPaste your resume. When finished, type END on a new line:")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def build_prompt(resume, role):
    return (
        f"Review the following resume for the target job role: '{role}'.\n\n"
        "Give feedback in these sections:\n"
        "1. Overall Impression (2-3 lines)\n"
        "2. Missing or Weak Sections\n"
        "3. Grammar & Formatting Issues\n"
        "4. Suggestions to Better Showcase Skills for this role\n"
        "5. A Score out of 10 with one line of reasoning\n\n"
        f"RESUME:\n{resume}"
    )


def main():
    print("=" * 55)
    print("        RESUME REVIEW AGENT (AI Agent)")
    print("=" * 55)

    role = input("\nWhat job role are you targeting? (e.g. Data Analyst): ").strip()
    resume = get_resume_text()

    if not resume.strip():
        print("No resume text received. Exiting.")
        return

    print("\n⏳ Analysing your resume...\n")
    feedback = ask_ai(build_prompt(resume, role), SYSTEM)

    print("=" * 55)
    print("               RESUME FEEDBACK")
    print("=" * 55)
    print(feedback)
    print("=" * 55)

    if input("\nSave feedback to a file? (y/n): ").strip().lower() == "y":
        with open("resume_feedback.txt", "w", encoding="utf-8") as f:
            f.write(feedback)
        print("✅ Saved to resume_feedback.txt")


if __name__ == "__main__":
    main()
