# 🤖 Rule-Based Python Chatbot

A beginner-friendly, command-line chatbot built entirely with **Python standard libraries**. The chatbot recognises common phrases and responds using a predefined set of rules — no external packages or AI services required.

> **Project type:** Python Internship Submission

---

## 📋 Project Overview

This project demonstrates core Python programming concepts through a practical, interactive application. The chatbot:

- Greets the user on startup and displays a menu of supported commands.
- Accepts user input in a continuous loop.
- Matches input against predefined rules (case-insensitive) and returns an appropriate response.
- Handles unknown inputs gracefully.
- Tracks the total number of user messages per session.
- Saves the entire conversation history to `chat_log.txt` upon exit.

---

## ✨ Features

| Feature | Description |
|---|---|
| **Predefined Rules** | 11 recognised inputs with unique responses |
| **Case-Insensitive Matching** | `HELLO`, `Hello`, and `hello` all work |
| **Unknown Input Handling** | Friendly fallback message for unrecognised phrases |
| **Message Counter** | Displays total messages sent when the user exits |
| **Chat Logging** | Full conversation saved to `chat_log.txt` with timestamp |
| **Startup Menu** | Lists all available commands at launch |
| **Error Handling** | Handles empty input, `Ctrl+C`, and unexpected errors |

---

## 🧠 Concepts Used

- **Functions & Docstrings** — modular design with `display_menu()`, `get_response()`, `save_chat()`, `main()`
- **Dictionaries** — rule-to-response mapping
- **`while` Loop** — continuous conversation loop
- **`if-elif` / Conditional Logic** — input matching and exit detection
- **String Methods** — `.strip()`, `.lower()` for normalisation
- **`input()` / `print()`** — user I/O
- **File Handling** — writing conversation logs with `open()`
- **Exception Handling** — `try/except` for graceful error recovery
- **`datetime` Module** — timestamping the chat log
- **`os.path`** — portable file-path construction

---

## 🚀 How to Run

### Prerequisites

- Python **3.6+** (no external packages needed)

### Steps

```bash
# 1. Navigate to the project folder
cd basic_chatbot

# 2. Run the chatbot
python chatbot.py
```

The chatbot will display a welcome menu and wait for your input. Type any supported command and press **Enter**. Type `bye` or `exit` to end the session.

---

## 💬 Example Conversation

```
=======================================================
       🤖  RULE-BASED PYTHON CHATBOT  🤖
=======================================================

  Welcome! I am your friendly chatbot.
  Here are the commands I understand:

  ┌─────────────────────────────────────────┐
  │  hello / hi / hey  –  Greet me          │
  │  how are you       –  Ask how I'm doing │
  │  what is your name –  Learn my name     │
  │  who created you   –  Learn my origin   │
  │  what can you do   –  See my abilities  │
  │  help              –  Show help info    │
  │  thank you         –  Thank me          │
  │  bye / exit        –  End the chat      │
  └─────────────────────────────────────────┘

-------------------------------------------------------

Bot: Hello! I'm your chatbot. Type anything to start chatting!

You: hello
Bot: Hi! Nice to meet you.

You: how are you
Bot: I am fine, thanks for asking.

You: What is AI?
Bot: Sorry, I don't understand that yet. Type 'help' for a list of commands.

You: what is your name
Bot: I am a Python Chatbot.

You: thank you
Bot: You're welcome!

You: bye
Bot: Goodbye! Have a great day.

=======================================================
  📊  You sent 5 messages during this chat.
=======================================================

💾  Conversation saved to 'chat_log.txt'
```

---

## 📂 Project Structure

```
basic_chatbot/
│
├── chatbot.py        # Main chatbot source code
├── chat_log.txt      # Auto-generated conversation log
└── README.md         # Project documentation (this file)
```

---

## 🔮 Future Improvements

| Improvement | Description |
|---|---|
| **AI-Powered Responses** | Integrate the OpenAI API (GPT) for intelligent, context-aware replies |
| **Voice-Based Chatbot** | Add speech recognition & text-to-speech using `SpeechRecognition` and `pyttsx3` |
| **GUI Version** | Build a graphical interface with **Tkinter** or **PyQt** |
| **Database Storage** | Store conversations in **SQLite** or **MongoDB** for persistent history |
| **Natural Language Processing** | Use **spaCy** or **NLTK** for intent detection and entity extraction |
| **Web Interface** | Deploy as a web app with **Flask** or **Django** |
| **Multi-Language Support** | Respond in multiple languages using translation APIs |

---

## 📜 License

This project is open-source and available for educational purposes.

---

> Built with ❤️ using Python
