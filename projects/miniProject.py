def quizProgram():
    print("Welcome to the  Random Quiz!")
    score = 0
    questions = [
        {"question": "what is the most important postions in football?",
            "options": ["a) quarterback", "b) wide reciver", "c) running back", "d) linebacker"],
            "answer": "a"},
        {"question": "what is the best team in NFl histroy?",
            "options": ["a) patriots", "b) steelers", "c) cowboys", "d) 49ers"],
            "answer": "a"},
        {"question": "Who is the hishest rated team in the NFL right now?",
            "options": ["a) colts", "b) lions", "c) eagles", "d) patriots"],
            "answer": "d"},
        {"question": "who the best wide reciver in NFL history?",
            "options": ["a) Jamar chase", "b) Ceedee Lamb", "c) Jerry Rice", "d) Justin Jefferson"],
            "answer": "c"},
        {"question": "What team has the longest superbowl streak?",
            "options": ["a) chiefs", "b) bills", "c) patriots", "d) eagles"],
            "answer": "b"},
        {"question": "who wont the super bowl in 2024?",
            "options": ["a) chiefs", "b) eagles", "c) 49ers", "d) cowboys"],
            "answer": "a"},
        {"question": "who has the most reciving yards in the last three years?",
            "options": ["a) justin jefferson", "b) Jamar chase", "c) cooper kupp", "d) tyreek hill"],
            "answer": "b"},
        {"question": "who has the most rushing yards in the last three years?",
            "options": ["a) derrick henrey", "b) christian mccaffrey", "c) saquon barkley", "d) dalvin cook"],
            "answer": "a"},
        {"question": "who has the most touchdowns in one NFL season?",
            "options": ["a) laDainian tomlinson", "b) emmitt smith", "c) randy moss", "d) marvin harrison"],
            "answer": "a"},
        {"question": "who is the best corner of all time?",
            "options": ["a) deion sanders", "b) darrelle revis", "c) richard sherman", "d) rod woodson"],
            "answer": "a"}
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
            print(f"Wrong! The correct answer was {q['answer']}.\n")

    print(f"Your final score is {score} out of {len(questions)}.")
    percentage = (score / len(questions)) * 100
    print(f"You scored {percentage}%.")





def pythonQuiz():
    print("Welcome to the  Random Quiz!")
    score = 0
    questions = [
        {"question": "what function prints the specified message to the screen, or other standard output device?",
            "options": ["a) input()", "b) print()", "c) output()", "d) display()"],
            "answer": "b"},
        {"question": "Which of the following is used to define a block of code in Python?",
            "options": ["a) Curly braces {}", "b) Parentheses ()", "c) Indentation", "d) Square brackets []"],
            "answer": "c"},
        {"question": "Which keyword is used to create a function in Python?",
            "options": ["a) fun", "b) def", "c) function", "d) print"],
            "answer": "b"},
        {"question": "which keyword is used to create a loop in python?",
            "options": ["a) for", "b) loop", "c) while", "d) print"],
            "answer": "a"},
        {"question": "which of the following is an a operator symbol in python?",
            "options": ["a) +", "b) -", "c) /", "d) all of the above"],
            "answer": "d"},
        {"question": "what does a python float do?",
            "options": ["a) stores whole numbers", "b) stores decimal numbers", "c) stores text", "d) stores true or false values"],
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
            print(f"Wrong! The correct answer was {q['answer']}.\n")

    print(f"Your final score is {score} out of {len(questions)}.")
    percentage = (score / len(questions)) * 100
    print(f"You scored {percentage}%.")
pythonQuiz()