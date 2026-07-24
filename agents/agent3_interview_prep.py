"""
Agent 3: Interview Preparation Agent  (PDF idea #10)
----------------------------------------------------
An AI agent that runs a MOCK INTERVIEW. It asks questions one by one,
listens to your answer, gives constructive feedback on each answer,
and at the end summarises your strengths and what to improve.

You choose the category: HR / Technical / Aptitude / Communication.

Run it with:   python agent3_interview_prep.py
"""

from ai_engine import ask_ai

SYSTEM = (
    "You are a friendly but professional job interviewer and coach. "
    "Ask one interview question at a time. When given an answer, rate it "
    "out of 10 and give 2 short tips to improve. Be encouraging."
)

CATEGORIES = {
    "1": "HR / Behavioural",
    "2": "Technical (Programming)",
    "3": "Aptitude / Problem Solving",
    "4": "Communication Skills",
}


def get_question(category, number, asked):
    prompt = (
        f"Category: {category}. Give interview question number {number}. "
        f"Do NOT repeat any of these already-asked questions: {asked}. "
        "Return ONLY the question text, nothing else."
    )
    return ask_ai(prompt, SYSTEM)


def get_feedback(category, question, answer):
    prompt = (
        f"Category: {category}\n"
        f"Question: {question}\n"
        f"Candidate's answer: {answer}\n\n"
        "Give: a score out of 10, then 2 short improvement tips. Keep it brief."
    )
    return ask_ai(prompt, SYSTEM)


def main():
    print("=" * 55)
    print("     INTERVIEW PREPARATION AGENT (AI Agent)")
    print("=" * 55)

    print("\nChoose an interview category:")
    for k, v in CATEGORIES.items():
        print(f"  {k}. {v}")
    category = CATEGORIES.get(input("Choose (1-4): ").strip(), "HR / Behavioural")

    try:
        num_q = int(input("How many questions? (e.g. 3): ").strip())
    except ValueError:
        num_q = 3

    asked = []
    all_answers = []

    for i in range(1, num_q + 1):
        question = get_question(category, i, asked)
        asked.append(question)

        print("\n" + "-" * 55)
        print(f"Question {i}: {question}")
        print("-" * 55)
        answer = input("Your answer:\n> ")
        all_answers.append(answer)

        print("\n📝 Feedback:")
        print(get_feedback(category, question, answer))

    # Final summary (the agent reflects on the whole session)
    print("\n" + "=" * 55)
    print("            FINAL INTERVIEW SUMMARY")
    print("=" * 55)
    combined = "\n".join(
        f"Q{i+1}: {asked[i]}\nA: {all_answers[i]}" for i in range(len(asked))
    )
    summary_prompt = (
        f"Category: {category}. Here is the full mock interview:\n{combined}\n\n"
        "Summarise the candidate's overall strengths, top 3 areas to improve, "
        "and one motivational closing line."
    )
    print(ask_ai(summary_prompt, SYSTEM))


if __name__ == "__main__":
    main()
