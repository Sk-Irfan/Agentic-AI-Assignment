"""
Agent 1: Smart Email Assistant  (PDF idea #1)
---------------------------------------------
An AI agent that writes professional emails for many situations
(job application, leave request, meeting invite, complaint, follow-up...)
in a tone you choose (formal / friendly / persuasive / concise),
and lets you regenerate or change the tone based on your feedback.

Run it with:   python agent1_email_assistant.py
"""

from ai_engine import ask_ai

# The "personality" of this agent
SYSTEM = (
    "You are a professional Email Writing Assistant. "
    "You write clear, well-structured, ready-to-send emails. "
    "Always include a Subject line, a greeting, a body, and a sign-off."
)

EMAIL_TYPES = {
    "1": "Job Application",
    "2": "Leave Request",
    "3": "Meeting Invitation",
    "4": "Customer Support Reply",
    "5": "Complaint",
    "6": "Follow-up Email",
}

TONES = {
    "1": "formal",
    "2": "friendly",
    "3": "persuasive",
    "4": "concise",
}


def build_prompt(email_type, tone, details):
    return (
        f"Write a {tone} '{email_type}' email.\n"
        f"Here are the details from the user: {details}\n"
        f"Return only the email, starting with 'Subject:'."
    )


def main():
    print("=" * 55)
    print("       SMART EMAIL ASSISTANT (AI Agent)")
    print("=" * 55)

    # Step 1: choose email type
    print("\nWhat kind of email do you want to write?")
    for k, v in EMAIL_TYPES.items():
        print(f"  {k}. {v}")
    email_type = EMAIL_TYPES.get(input("Choose (1-6): ").strip(), "General")

    # Step 2: choose tone
    print("\nChoose a writing tone:")
    for k, v in TONES.items():
        print(f"  {k}. {v.title()}")
    tone = TONES.get(input("Choose (1-4): ").strip(), "formal")

    # Step 3: get details
    details = input(
        "\nDescribe what the email should say "
        "(e.g. 'Apply for Python developer role at TCS, 2 yrs experience'):\n> "
    )

    # Step 4: generate, then allow regenerate / tone change (the 'agentic' loop)
    while True:
        prompt = build_prompt(email_type, tone, details)
        email = ask_ai(prompt, SYSTEM)

        print("\n" + "-" * 55)
        print(email)
        print("-" * 55)

        print("\nWhat next?")
        print("  1. Accept & finish")
        print("  2. Regenerate (try again)")
        print("  3. Change tone")
        print("  4. Add / change details")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            print("\n✅ Great! Copy the email above. Goodbye!")
            break
        elif choice == "3":
            print("\nChoose new tone:")
            for k, v in TONES.items():
                print(f"  {k}. {v.title()}")
            tone = TONES.get(input("Choose (1-4): ").strip(), tone)
        elif choice == "4":
            details = input("Enter new details:\n> ")
        # choice 2 (regenerate) just loops again


if __name__ == "__main__":
    main()
