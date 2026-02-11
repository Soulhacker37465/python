Questions = [
    "What is the capital of Uttar Pradesh ?",
    "What is the most beautofull place of india ?",
    "What is the longest river in India ?",
    "What is The Largest river on Earth ?",
    "What is The Largest Tree on Earth ?",
    "What is The Largest country on Earth ?"
]

options = [
    ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Lucknow"],
    ["A. Delhi", "B. Darjling ", "C. Guhati", "D. goa"],
    ["A. ganga", "B. yamuna", "C. Gomti", "D. saryu"],
    ["A. Amazon", "B. Nile", "C. Ganga", "D. sindhu"],
    ["A. Giant Sequoia", "B. General Sherman", "C. mango", "D. Apple"],
    ["A. Russia ", "B. India", "C. USA", "D. Chaina"]
]

answers = ['D', 'B', 'A', 'B', 'B', 'A']

prize_money = [1000, 5000, 10000, 50000, 100000, 1000000]

print(" Welcome to The Kon Banega Carodpati ")
total_won = 0

for i in range(len(Questions)):
    print(f"\nQuestion {i + 1}: {Questions[i]}")
    for opt in options[i]:
        print(opt)
    user = input("Enter your answer (A/B/C/D) or Q to quit: ").upper()
    

    if user == "Q":
        print("YOu Quit The Game")
        break

    if user == answers[i]:
        print("Your answer is correct")
        total_won = total_won + prize_money[i]
        print(f"You Won ${prize_money[i]}")

    else:
        print(f"❌ Wrong Answer! The correct answer was {answers[i]}")
        break