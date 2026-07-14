# CodeAlpha Python Programming Internship — Tasks

This repository contains solutions to all four Python Programming tasks from
the **CodeAlpha Internship Program**. Each task is a self-contained project
in its own folder, with its own script and README.

> Note: CodeAlpha requires completing only 2–3 of the 4 tasks for
> certification, but all four are included here.

## Projects

| Task | Folder | Description |
|------|--------|-------------|
| 1 | [`CodeAlpha_HangmanGame`](./CodeAlpha_HangmanGame) | Text-based Hangman game |
| 2 | [`CodeAlpha_StockPortfolioTracker`](./CodeAlpha_StockPortfolioTracker) | Stock investment calculator with file export |
| 3 | [`CodeAlpha_TaskAutomation`](./CodeAlpha_TaskAutomation) | Script to extract email addresses from a text file |
| 4 | [`CodeAlpha_Chatbot`](./CodeAlpha_Chatbot) | Rule-based command-line chatbot |

## Requirements
- Python 3.7+
- No external dependencies — everything uses the Python standard library
  (`random`, `os`, `re`, `csv`, `datetime`)

## How to Run Any Task
```bash
cd <task-folder>
python <script_name>.py
```

## Uploading to GitHub
As per the internship instructions, each task should ideally live in its
own repository named `CodeAlpha_ProjectName`. You can either:

1. **Push this whole folder as one repo** (e.g. `CodeAlpha_PythonInternship`)
   containing all four subfolders, or
2. **Split each subfolder into its own repo**, matching each folder name
   exactly (`CodeAlpha_HangmanGame`, `CodeAlpha_StockPortfolioTracker`,
   `CodeAlpha_TaskAutomation`, `CodeAlpha_Chatbot`) — this matches the
   `CodeAlpha_ProjectName` naming convention from the instructions most
   closely.

### Quick push example (per-task repo)
```bash
cd CodeAlpha_HangmanGame
git init
git add .
git commit -m "Initial commit: CodeAlpha Hangman Game"
git branch -M main
git remote add origin https://github.com/<your-username>/CodeAlpha_HangmanGame.git
git push -u origin main
```
Repeat for each of the other three folders, adjusting the repo name and
commit message.

## Author
Built as part of the CodeAlpha Python Programming Internship.
