"""
CodeAlpha Python Programming Internship - Task 4
Basic Chatbot

A simple rule-based chatbot that responds to predefined user inputs
like greetings and farewells.

Key Concepts Used: if-elif, functions, loops, input/output.
"""

import random

RESPONSES = {
    "hello": ["Hi!", "Hello there!", "Hey! How can I help you today?"],
    "hi": ["Hi!", "Hello there!", "Hey! How can I help you today?"],
    "how are you": ["I'm fine, thanks!", "Doing great, thanks for asking!"],
    "what is your name": ["I'm a simple CodeAlpha chatbot!", "You can call me CodeBot."],
    "what can you do": ["I can chat with you using a few basic commands. Try saying 'hello' or 'bye'!"],
    "thank you": ["You're welcome!", "Anytime!"],
    "thanks": ["You're welcome!", "Anytime!"],
    "bye": ["Goodbye!", "See you later!", "Bye! Take care!"],
    "goodbye": ["Goodbye!", "See you later!", "Bye! Take care!"],
}

FAREWELL_KEYWORDS = {"bye", "goodbye"}
DEFAULT_RESPONSES = [
    "I'm not sure I understand. Could you rephrase that?",
    "Sorry, I didn't get that. Try saying 'hello' or 'bye'.",
    "Hmm, I don't have an answer for that yet.",
]


def get_response(user_input):
    """Return a chatbot reply based on simple keyword matching."""
    cleaned_input = user_input.lower().strip().strip("!?.")

    for keyword, replies in RESPONSES.items():
        if keyword in cleaned_input:
            return random.choice(replies), keyword in FAREWELL_KEYWORDS

    return random.choice(DEFAULT_RESPONSES), False


def chat():
    print("=" * 50)
    print("CodeAlpha ChatBot")
    print("Type 'hello', 'how are you', 'thanks', or 'bye' to get started.")
    print("=" * 50)

    while True:
        user_input = input("You: ")

        if not user_input.strip():
            print("Bot: Please type something!")
            continue

        reply, is_farewell = get_response(user_input)
        print(f"Bot: {reply}")

        if is_farewell:
            break


if __name__ == "__main__":
    chat()
