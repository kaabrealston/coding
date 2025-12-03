

def quizProgram():
    print("Welcome to the  Random Quiz!")
    score = 0
    questions = [
        {"question": "what game company mad call of duty?",
            "options": ["a) Activision", "b) Ubisoft", "c) Epicgames", "d) Nintendo"],
            "answer": "a"},
        {"question": "Which planet is known as the Red Planet?",
            "options": ["a) Earth", "b) Mars", "c) Jupiter", "d) Saturn"],
            "answer": "b"},
        {"question": "What is the largest ocean on Earth?",
            "options": ["a) Atlantic Ocean", "b) Indian Ocean", "c) Arctic Ocean", "d) Pacific Ocean"],
            "answer": "d"},
        {"question": "who the best wide reciver in NFL history'?",
            "options": ["a) Jamar chase", "b) Ceedee Lamb", "c) Jerry Rice", "d) Justin Jefferson"],
            "answer": "c"},
        {"question": "What is the chemical symbol for water?",
            "options": ["a) CO2", "b) H2O", "c) O2", "d) NaCl"],
            "answer": "b"}
    ]

    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)
        answer = input("Your answer (a/b/c/d): ").lower()
        if answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print("Wrong! The correct answer was {q['answer']}.\n")

    print(f"Your final score is {score} out of {len(questions)}.")
    percentage = (score / len(questions)) * 100
    print(f"You scored {percentage}%.")

quizProgram()