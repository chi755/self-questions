questions = [
    "시간 가는 줄 모르고 했던 일은?",
    "로봇으로 해결해 보고 싶은 문제는?",
    "6개월 뒤의 나에게 바라는 한 가지는?",
    "공부해보니 어떤 느낌이 들어?",
    "지금 너가 되고 싶은 사람의 모습은 뭐야?"
]

def ask_questions(questions):
    answers = {}

    for question in questions:
        answer = input(f"{question} ")
        while answer == "":
            answer = input("입력이 되지않았습니다 ")
        answers[question] = answer
    return answers

def save_answers(answers):
    with open("answers.txt", "w", encoding="utf-8") as f:
        for question in answers:
            f.write(f"Q. {question}\n")
            f.write(f"A. {answers[question]}\n")

def show_last_answers():
    try:
        with open("answers.txt", "r", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("첫 기록이야! ") 

show_last_answers()
answers = ask_questions(questions)
save_answers(answers)
print("저장 완료!")



