quiz = {
    1: {
        "Question": "Which is the most popular programming language currently",
        "Answer": "Python"
    },
    2: {
        "Question": "Who is the prime minister of India",
        "Answer": "Narendra Modi"
    },
    3: {
        "Question": "What is the full form of HTML programming language",
        "Answer": "Hyper Text Markup Language"
    }
}

#print(quiz)
#print(len(quiz))

#print(quiz[1])

for i in range(1,len(quiz) + 1):
    #print(i)
    print(f"Que. {i} {quiz[i]['Question']}")
    ans = input("Enter the answer: ")
    if ans == quiz[i]["Answer"]:
        print("Coorect Answer!")
    else:
        print("Wrong Answer!")

