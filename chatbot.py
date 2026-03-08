import datetime

print("🤖 Welcome to AI Chatbot")
name = input("Bot: What is your name? ")

print("Bot: Nice to meet you", name)

while True:
    user = input(name + ": ").lower()        

    if "hello" in user or "hi" in user:
        print("Bot: Hello", name, "How can I help you?")

    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%H:%M")
        print("Bot: Current time is", current_time)

    elif "joke" in user:
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif "bye" in user:
        print("Bot: Goodbye", name, "Have a nice day!")
        break

    else:
        print("Bot: Sorry, I didn't understand that.")