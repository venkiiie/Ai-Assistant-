import datetime
import random
import webbrowser
import os
import sys

ASSISTANT_NAME = "Nova"

GREETINGS = [
    "Hello! I'm Nova, your simple AI assistant.",
    "Hi there! Nova at your service.",
    "Hey! Ready to help you today."
]

JOKES = [
    "Why did the computer show up at work late? It had a hard drive.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why was the math book sad? It had too many problems."
]

HELP_TEXT = """
Simple AI Assistant commands:
- hello / hi / hey : Greet the assistant
- time : Show current time
- date : Show today's date
- open [website] : Open a website in your browser (for example: open youtube.com)
- joke : Tell a random joke
- calc [expression] : Calculate a simple math expression (for example: calc 2+3*4)
- note [text] : Save a quick note in notes.txt
- read notes : Read your saved notes
- help : Show this help message
- exit / quit : Close the assistant
"""


def get_current_time():
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")


def get_current_date():
    today = datetime.date.today()
    return today.strftime("%A, %B %d, %Y")


def open_website(command_parts):
    if len(command_parts) < 2:
        return "Please tell me which website to open, for example: open youtube.com"

    url = command_parts[1]
    if not url.startswith("http"):
        url = f"https://{url}"

    try:
        webbrowser.open(url)
        return f"Opening {url}..."
    except Exception as error:
        return f"I couldn't open the website. Error: {error}"


def save_note(text):
    if not text:
        return "Please type a note after the command, for example: note buy milk"

    with open("notes.txt", "a", encoding="utf-8") as file:
        file.write(f"{datetime.datetime.now()}: {text}\n")

    return "I've saved your note."


def read_notes():
    if not os.path.exists("notes.txt"):
        return "No notes found yet. Use the note command to save something."

    with open("notes.txt", "r", encoding="utf-8") as file:
        content = file.read().strip()

    return content or "No notes found yet."


def calculate(expression):
    try:
        cleaned = expression.replace("^", "**")
        result = eval(cleaned, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception:
        return "I couldn't calculate that. Please use a simple math expression like 2+3*4."


def respond(command):
    command = command.strip().lower()
    parts = command.split()

    if command in {"hello", "hi", "hey"}:
        return random.choice(GREETINGS)
    if command == "help":
        return HELP_TEXT
    if command == "time":
        return f"The current time is {get_current_time()}."
    if command == "date":
        return f"Today's date is {get_current_date()}."
    if parts and parts[0] == "open":
        return open_website(parts)
    if command == "joke":
        return random.choice(JOKES)
    if parts and parts[0] == "calc":
        return calculate(" ".join(parts[1:]))
    if parts and parts[0] == "note":
        return save_note(" ".join(parts[1:]))
    if command == "read notes":
        return read_notes()
    if command in {"exit", "quit"}:
        return None

    return "I did not understand that command. Type help to see what I can do."


def main():
    print(random.choice(GREETINGS))
    print("Type help to see what I can do.")

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue

        result = respond(user_input)
        if result is None:
            print("Goodbye! Have a great day.")
            break

        print(f"{ASSISTANT_NAME}: {result}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
