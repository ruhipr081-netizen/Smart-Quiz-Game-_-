import random

easy_question = [
    {"q": "what is 6+7??😐", "a": "13"},
    {"q": "what color is the grass??🦗", "a":"green"}
]

medium_question =[
    {"q": "what is 6*7??6️⃣7️⃣", "a": "42"},
    {"q": "when was the gen-z protest in nepal??🔫", "a": "september "}

]
hard_question =[
    {"q": "chealsea or madrid?🧐", "a": "barcelona😁"},
    {"q": "in which month was the gen-z protest of nepal??🙈", "a": "september"}
]

score = 0
print ("❤️.....welcome to quiz game......😁")

level = input("choose level😜 (easy/medium/hard):")

if level == "easy":
    questions=easy_question
elif level=="medium":
    questions=medium_question
elif level == "hard":
    questions = hard_question
else:
    print("Invalid choice😟, defaulting to easy😒")
    questions=easy_question

    random.shuffle(questions)

for q in questions:
    print("\n"+q["a"])
    user_answer = input("your answer🤩:").lower()

    if user_answer == q["a"]:
        print("Correct!!😮")
        score = score+1
    else:
        print("Wrong..😭 Correct Answer is" + q["a"])

print("\n Your score✨ is:", score)

    


