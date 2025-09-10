from Question import Question
# feild = ['carpet','table','chair']
# other = ['water', 'glass','jug']
# feild.append('other')
# feild.insert(0,'other')
# print(feild)

# input1 = float(input("Enter a new item for the field: "))
# operator = input("Enter Operator")
# input2 = float(input("Enter a new item for other: "))

# print(input1 / input2)

# a = (1,2,3,4)
# a[1]=3
# print(a)

# a = {'jan':'January','feb':'February','mar':'March'}
# print(a['jan'])

# i=1
# while i>=5:
#     print(i)
#     i += 1
# print('Loop end')


# try:
#     a = 8/0
#     number = int(input("Enter a number: "))
#     print(number)
# except ValueError:
#     print("Invalid input. Please enter a valid number.")
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")

# employee_file = open("employee.txt", "r")
# print(employee_file.readlines()[1])
# employee_file.close()

question_prompts = [
    "what color are apples? \n(a) Red/Green\n(b) Purple\n(c) Orange\n\n",
    "what color are Bananas? \n(a) Teal\n(b) Magenta\n(c) Yellow\n\n",
    "what color are strawberries?\n(a) Yellow\n(b) Red\n(c) Blue\n\n"
]
questions = [
    Question(question_prompts[0], "a"),
    Question(question_prompts[1], "c"),
    Question(question_prompts[2], "b")
]

def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print(f"You got {score}/{len(questions)} questions correct!")

run_test(questions)