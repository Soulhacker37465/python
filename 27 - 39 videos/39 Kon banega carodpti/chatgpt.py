# kbc.py - Simple "Kaun Banega Crorepati" style quiz using lists
import random
import sys

# Each question is stored as a dictionary inside a list.
# You can add/remove or edit questions here.
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A: Mumbai", "B: Kolkata", "C: New Delhi", "D: Chennai"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A: Earth", "B: Mars", "C: Venus", "D: Jupiter"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'Hamlet'?",
        "options": ["A: Charles Dickens", "B: William Wordsworth", "C: William Shakespeare", "D: George Bernard Shaw"],
        "answer": "C"
    },
    {
        "question": "Which language is primarily used for Android app development?",
        "options": ["A: Swift", "B: Kotlin", "C: Ruby", "D: C#"],
        "answer": "B"
    },
    {
        "question": "Which gas do plants primarily absorb from the atmosphere?",
        "options": ["A: Oxygen", "B: Nitrogen", "C: Carbon Dioxide", "D: Hydrogen"],
        "answer": "C"
    },
    {
        "question": "Who is known as the 'Father of Computers'?",
        "options": ["A: Charles Babbage", "B: Alan Turing", "C: Thomas Edison", "D: Nikola Tesla"],
        "answer": "A"
    },
    {
        "question": "What is H2O commonly known as?",
        "options": ["A: Salt", "B: Water", "C: Oxygen", "D: Hydrogen"],
        "answer": "B"
    },
    {
        "question": "Which ocean is the largest by area?",
        "options": ["A: Atlantic", "B: Indian", "C: Arctic", "D: Pacific"],
        "answer": "D"
    },
    {
        "question": "Which element has the chemical symbol 'Fe'?",
        "options": ["A: Fluorine", "B: Iron", "C: Francium", "D: Fermium"],
        "answer": "B"
    },
    {
        "question": "What is the square root of 144?",
        "options": ["A: 10", "B: 12", "C: 14", "D: 16"],
        "answer": "B"
    },
]

# Game state
score = 0
question_number = 0
lifeline_5050_available = True

def use_5050(options, correct_letter):
    """Return options after removing two wrong choices (50-50 lifeline)."""
    # Map letters to indices
    letter_to_index = {"A": 0, "B": 1, "C": 2, "D": 3}
    correct_index = letter_to_index[correct_letter]
    all_indices = [0, 1, 2, 3]
    wrong_indices = [i for i in all_indices if i != correct_index]
    # remove two wrong indices randomly (keep one wrong and the correct)
    keep_wrong = random.choice(wrong_indices)
    keep_indices = sorted([correct_index, keep_wrong])
    # Build a new options list with placeholders for removed options
    new_options = []
    for i, opt in enumerate(options):
        if i in keep_indices:
            new_options.append(opt)
        else:
            new_options.append("-- removed --")
    return new_options

def ask_question(qobj):
    global lifeline_5050_available, score
    print("\n" + "-" * 60)
    print(f"Q: {qobj['question']}")
    for opt in qobj["options"]:
        print(opt)
    print("\nEnter A/B/C/D to answer, '5050' to use 50-50 lifeline (if available), or 'quit' to exit.")

    while True:
        ans = input("Your choice: ").strip().upper()
        if ans == "QUIT":
            print("You chose to quit. Final score:", score)
            sys.exit(0)

        if ans == "5050":
            if not lifeline_5050_available:
                print("Sorry, 50-50 lifeline already used.")
                continue
            # apply 50-50
            lifeline_5050_available = False
            reduced = use_5050(qobj["options"], qobj["answer"])
            print("\n50-50 applied! Two wrong options removed:")
            for opt in reduced:
                print(opt)
            print("Now enter A or B or C or D (note removed options are not valid).")
            continue

        if ans in ("A", "B", "C", "D"):
            if ans == qobj["answer"]:
                print("Correct! +1 point.")
                score += 1
            else:
                print(f"Wrong. The correct answer was {qobj['answer']}.")
            break
        else:
            print("Invalid input. Type A, B, C or D, '5050', or 'quit'.")

def main():
    global question_number
    print("=" * 60)
    print("WELCOME to Kaun Banega Crorepati (KBC) — Python Edition")
    print("Answer questions to earn points. One lifeline: 50-50 (use once).")
    print("=" * 60)

    # Shuffle questions so each game is different
    random.shuffle(questions)

    # You can limit how many questions to ask; here we ask all available.
    for q in questions:
        question_number += 1
        print(f"\nQuestion #{question_number}")
        ask_question(q)

    print("\n" + "=" * 60)
    print(f"Game Over! Your final score: {score} out of {len(questions)}.")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()
