# CodeAlpha Hangman Game

A simple text-based Hangman game built in Python for the **CodeAlpha Python Programming Internship** (Task 1).

## Description
The player tries to guess a hidden word one letter at a time. Each incorrect
guess draws another part of the hangman figure. The player loses after
6 incorrect guesses, or wins by revealing the full word first.

## Features
- Random word chosen from a predefined word list
- ASCII-art hangman drawing that updates with each wrong guess
- Input validation (rejects repeated guesses and non-letter input)
- Option to play again after each round

## Key Concepts Used
`random`, `while` loop, `if-else`, strings, lists

## How to Run
```bash
python hangman.py
```

## Example
```
Word: _ _ _ _ _ _
Incorrect guesses: 0/6
Guess a letter: p
Correct guess!
```

## Author
Built as part of the CodeAlpha Python Programming Internship.
