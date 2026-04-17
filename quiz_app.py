import json
import random
import os

def load_questions(filename="output.json"):
    """Loads the questions from the JSON file."""
    if not os.path.exists(filename):
        print(f"Error: {filename} not found. Please run the extractor script first.")
        return None
    
    with open(filename, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            print("Error: Failed to decode JSON. File might be corrupted.")
            return None

def run_quiz():
    questions = load_questions()
    if not questions:
        return

    # Pick a random question
    question_data = random.choice(questions)
    
    print("\n" + "="*50)
    #print(f"SECTION: {question_data.get('section', 'N/A')}")
    print(f"QUESTION: {question_data.get('question', 'No question text found')}")
    print("="*50)

    options = question_data.get('options', [])
    if not options:
        print("No options available for this question.")
        return

    # Display options from the new list format
    for opt in options:
        print(f"{opt.get('label', '?')}) {opt.get('text', 'No text')}")
    print("="*50)
    user_answer = input("Your answer (A, B, C, or D) or 'q' to quit: ").strip().upper()

    if user_answer == 'Q':
        print("Thanks for playing!")
        return

    # Compare user answer with the correct answer text or label
    if 'answer' in question_data:
        correct_text = question_data['answer']
        # Find the label for the correct answer text
        correct_label = next((opt.get('label') for opt in options if opt.get('text') == correct_text), None)
        if user_answer == correct_label:
            print("\n✅ CORRECT!")
        else:
            print(f"\n❌ WRONG. The correct answer was {correct_label}: {correct_text}")

        # Print explanation if available
        if 'explanation' in question_data:
            print(f"\nEXPLANATION:\n{question_data['explanation']}")
    else:
        print("\n(Note: No correct answer was stored in the JSON. Please check your source material!)")

    # Ask to play again
    if input("\nAnother question? (y/n): ").lower() == 'y':
        run_quiz()

if __name__ == "__main__":
    print("Welcome to the PDF Question Quiz!")
    run_quiz()