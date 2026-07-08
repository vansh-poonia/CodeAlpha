from datetime import datetime

print("=" * 50)
print("      BASIC AI CHATBOT")
print("=" * 50)
print("Type 'help' to see commands.")
print("Type 'exit' to quit.\n")

jokes = [
    "Why did the computer get cold? Because it left its Windows open!",
    "Python is my favorite snake.",
    "Programmers prefer dark mode because light attracts bugs!",
    "Debugging: Being the detective in a crime movie where you're also the criminal."
]

while True:

    user = input("You : ").lower().strip()

    # Exit
    if user == "exit":
        print("Bot : Goodbye! Have a nice day 😊")
        break

    # Help
    elif user == "help":
        print("""
Available Commands
------------------
hello
hi
how are you
your name
time
date
joke
calculator
python
bye
exit
""")

    # Greetings
    elif user in ["hello", "hi", "hey"]:
        print("Bot : Hello! Welcome 😊")

    elif "how are you" in user:
        print("Bot : I'm doing great! Thanks for asking.")

    elif "your name" in user:
        print("Bot : My name is CodeAlpha ChatBot.")

    elif user == "time":
        print("Bot :", datetime.now().strftime("%I:%M:%S %p"))

    elif user == "date":
        print("Bot :", datetime.now().strftime("%d-%m-%Y"))

    elif user == "python":
        print("Bot : Python is a powerful programming language.")

    elif user == "joke":
        import random
        print("Bot :", random.choice(jokes))

    elif user == "calculator":
        try:
            n1 = float(input("Enter First Number : "))
            op = input("Enter Operator (+,-,*,/) : ")
            n2 = float(input("Enter Second Number : "))

            if op == "+":
                print("Answer =", n1 + n2)
            elif op == "-":
                print("Answer =", n1 - n2)
            elif op == "*":
                print("Answer =", n1 * n2)
            elif op == "/":
                if n2 == 0:
                    print("Cannot divide by zero.")
                else:
                    print("Answer =", n1 / n2)
            else:
                print("Invalid Operator")

        except:
            print("Invalid Input")

    elif user == "bye":
        print("Bot : Bye! See you again.")

    else:
        print("Bot : Sorry, I don't understand. Type 'help' to see commands.")