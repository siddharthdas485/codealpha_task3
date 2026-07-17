"""
Rule-Based Chatbot
==================
A command-line chatbot that interacts with users using predefined rules
and responses. Built using only Python standard libraries.

Author  : Python Internship Project
Date    : 2026-06-23
Version : 1.0
"""

import os
from datetime import datetime


# ──────────────────────────────────────────────
# Predefined Rules (pattern → response mapping)
# ──────────────────────────────────────────────

RULES = {
    "hello": "Hi! Nice to meet you.",
    "hi": "Hello! How can I help you today?",
    "hey": "Hey there! What's up?",
    "how are you": "I am fine, thanks for asking.",
    "what is your name": "I am a Python Chatbot.",
    "who created you": "I was created as a Python internship project.",
    "what can you do": "I can answer basic questions and chat with you.",
    "help": "You can ask me things like 'hello', 'how are you', "
            "'what is your name', 'who created you', or 'what can you do'. "
            "Type 'bye' or 'exit' to quit.",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!",
    "bye": "Goodbye! Have a great day.",
    "exit": "Goodbye! Have a great day.",
}

# Commands that signal the user wants to end the chat
EXIT_COMMANDS = {"bye", "exit"}


# ──────────────────────────────────────────────
# Core Functions
# ──────────────────────────────────────────────

def display_menu():
    """Display a welcome banner and the list of available commands."""

    print("=" * 55)
    print("       🤖  RULE-BASED PYTHON CHATBOT  🤖")
    print("=" * 55)
    print()
    print("  Welcome! I am your friendly chatbot.")
    print("  Here are the commands I understand:")
    print()
    print("  ┌─────────────────────────────────────────┐")
    print("  │  hello / hi / hey  –  Greet me          │")
    print("  │  how are you       –  Ask how I'm doing │")
    print("  │  what is your name –  Learn my name     │")
    print("  │  who created you   –  Learn my origin   │")
    print("  │  what can you do   –  See my abilities  │")
    print("  │  help              –  Show help info    │")
    print("  │  thank you         –  Thank me          │")
    print("  │  bye / exit        –  End the chat      │")
    print("  └─────────────────────────────────────────┘")
    print()
    print("-" * 55)
    print()


def get_response(user_input):
    """
    Match the user's input against the predefined rules and return
    the appropriate response.

    Parameters
    ----------
    user_input : str
        The raw text entered by the user.

    Returns
    -------
    str
        The chatbot's response string.
    """

    # Normalize: strip whitespace and convert to lowercase
    cleaned = user_input.strip().lower()

    # Look up the cleaned input in our rules dictionary
    if cleaned in RULES:
        return RULES[cleaned]

    # If no rule matches, return a default "unknown" response
    return "Sorry, I don't understand that yet. Type 'help' for a list of commands."


def save_chat(conversation_history, message_count):
    """
    Save the complete conversation history to 'chat_log.txt' in the
    same directory as this script.

    Parameters
    ----------
    conversation_history : list of tuple
        Each tuple is (role, text) where role is 'User' or 'Bot'.
    message_count : int
        Total number of messages the user sent during the session.
    """

    # Build the path relative to the script's own directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "chat_log.txt")

    try:
        with open(log_path, "w", encoding="utf-8") as file:
            # Write a header with timestamp
            file.write("=" * 50 + "\n")
            file.write("  Chat Log — Rule-Based Python Chatbot\n")
            file.write("  Session: {}\n".format(
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))
            file.write("=" * 50 + "\n\n")

            # Write each line of the conversation
            for role, text in conversation_history:
                file.write("{}: {}\n".format(role, text))

                # Add a blank line after each Bot reply for readability
                if role == "Bot":
                    file.write("\n")

            # Write session summary
            file.write("-" * 50 + "\n")
            file.write("Total user messages: {}\n".format(message_count))
            file.write("-" * 50 + "\n")

        print("\n💾  Conversation saved to '{}'".format(log_path))

    except IOError as error:
        print("\n⚠️  Could not save chat log: {}".format(error))


def main():
    """
    Main loop of the chatbot.

    - Displays the startup menu.
    - Continuously accepts user input.
    - Matches input against rules and prints the response.
    - Tracks message count and conversation history.
    - Saves the log and displays stats on exit.
    """

    # Show the welcome menu
    display_menu()

    # Greet the user right away
    greeting = "Hello! I'm your chatbot. Type anything to start chatting!"
    print("Bot: {}\n".format(greeting))

    # Session tracking variables
    message_count = 0                       # number of user messages
    conversation_history = []               # list of (role, text) tuples
    conversation_history.append(("Bot", greeting))

    # ── Main conversation loop ──
    while True:
        try:
            # Read user input
            user_input = input("You: ")

        except (KeyboardInterrupt, EOFError):
            # Handle Ctrl+C or unexpected end-of-input gracefully
            print("\n")
            user_input = "bye"

        # ── Handle empty input ──
        if not user_input.strip():
            print("Bot: It looks like you didn't type anything. Try again!\n")
            continue

        # Record the user's message
        message_count += 1
        conversation_history.append(("User", user_input.strip()))

        # Get the chatbot's response
        response = get_response(user_input)

        # Display and record the response
        print("Bot: {}\n".format(response))
        conversation_history.append(("Bot", response))

        # ── Check for exit commands ──
        if user_input.strip().lower() in EXIT_COMMANDS:
            # Show session statistics
            print("=" * 55)
            print("  📊  You sent {} messages during this chat.".format(
                message_count
            ))
            print("=" * 55)

            # Save the full conversation to file
            save_chat(conversation_history, message_count)
            break


# ──────────────────────────────────────────────
# Entry Point
# ──────────────────────────────────────────────

if __name__ == "__main__":
    main()
