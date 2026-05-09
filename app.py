import time
import os
import json
from datetime import datetime, timedelta
import random

FILE = "future_inbox.json"

# Load messages from file
if os.path.exists(FILE):
    with open(FILE, "r") as f:
        try:
            messages = json.load(f)
        except:
            messages = []
else:
    messages = []

def save_messages():
    with open(FILE, "w") as f:
        json.dump(messages, f, indent=2)

def slow_type(text, speed=0.03):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(speed)
    print()

def add_message():
    slow_type("Write a message for your future self:")
    msg = input("> ")

    slow_type("In how many days should you see this message?")
    while True:
        try:
            days = int(input("> "))
            break
        except:
            print("Enter a valid number of days.")

    receive_time = (datetime.now() + timedelta(days=days)).isoformat()

    messages.append({
        "message": msg,
        "receive_time": receive_time,
        "read": False,
        "chaos": random.choice([True, False])
    })

    save_messages()
    slow_type("Message saved for future you! 🎉")

def view_inbox():
    now = datetime.now()
    due = [m for m in messages if not m["read"] and datetime.fromisoformat(m["receive_time"]) <= now]

    if not due:
        slow_type("No messages for now. Relax 😌")
        return

    for i, m in enumerate(due):
        slow_type(f"\n--- Message #{i+1} ---")
        if m["chaos"]:
            # optional playful chaos
            for c in m["message"]:
                print(random.choice(["", c, c.upper(), c*2]), end="", flush=True)
                time.sleep(0.01)
            print()
        else:
            slow_type(m["message"])
        m["read"] = True

    save_messages()

def menu():
    slow_type("\n=== FUTURE-YOU INBOX ===")
    slow_type("1. Write a message to future you")
    slow_type("2. View inbox")
    slow_type("3. Exit")

while True:
    menu()
    choice = input("> ")

    if choice == "1":
        add_message()
    elif choice == "2":
        view_inbox()
    elif choice == "3":
        slow_type("Good luck, future you! 🌟")
        break
    else:
        print("Invalid option. Try again.")




