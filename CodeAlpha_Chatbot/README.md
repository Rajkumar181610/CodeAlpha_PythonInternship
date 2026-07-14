# CodeAlpha Basic Chatbot

A simple rule-based chatbot built in Python for the **CodeAlpha Python
Programming Internship** (Task 4).

## Description
The chatbot matches keywords in user input (like "hello", "how are you",
"thanks", "bye") against a predefined set of responses and replies
accordingly. The conversation ends when the user says a farewell keyword.

## Features
- Keyword-based matching (not exact-match only, so phrases like
  "hello there" still work)
- Multiple randomized replies per keyword for more natural conversation
- Graceful handling of unrecognized input
- Ends the chat loop automatically on "bye" / "goodbye"

## Key Concepts Used
`if-elif`, functions, loops, input/output

## How to Run
```bash
python chatbot.py
```

## Example
```
You: hello
Bot: Hi!
You: how are you
Bot: I'm fine, thanks!
You: bye
Bot: Goodbye!
```

## Author
Built as part of the CodeAlpha Python Programming Internship.
