# ✅ TASK 2: Basic Chatbot
# Goal: Build a simple rule-based chatbot.
# Scope:
# Input from user like: "hello", "how are you", "bye".
# Predefined replies like: "Hi!", "I'm fine, thanks!", "Goodbye!".
# Key Concepts Used: if-elif, functions, loops, input/output.

import datetime
import random


def time():
    hour = datetime.datetime.now().hour
    if hour<=12 :
        return "Good morning"
    elif hour>12:
        return "Good afternoon"
    else:
        return "Good evening"




print("💬--------WELCOME TO MY CHATBOT--------🗨️")

print(f"ChatBot : Hello, {time()}")
print("ChatBot : I am your ChatBot")
print("ChatBot : What's your name: ")
name = input("You : ")
print(f"ChatBot : Welcome {name}!")

greetings=["Hello, Nice to meet you!", "Hi! How are you","hey! What's up"]
unknown_replies=["Sorry I can't understand that.","Can you repeat that?","Oh! that's great"]

while True:

    user = input("You (Type exit to end the chat any time) : ").lower()

    if user == "exit":
        print(f"Bye, {name}. Have a Great Day!")
        break
    elif user in ["hi","hello","hey"]:
        print(f"ChatBot : {random.choice(greetings)}")
    elif user in ["time","tell me the time"]:
        print(datetime.datetime.now().strftime("%I:%M %p"))
    else:
        print(f"ChatBot : {random.choice(unknown_replies)}")



