import time

notices = []
orders = []

# Updated timetable with your subjects
timetable = {
    "Monday": ["Maths", "English Language", "Urdu"],
    "Tuesday": ["English Literature", "Geography", "History"],
    "Wednesday": ["Maths", "Islamiat", "English Language"],
    "Thursday": ["Geography", "English Literature", "Urdu"],
    "Friday": ["History", "Maths", "Islamiat"]
}

# Progress per subject
progress = {
    "Maths": 75,
    "English Language": 80,
    "English Literature": 70,
    "Urdu": 85,
    "Geography": 65,
    "History": 68,
    "Islamiat": 90
}

def show_timetable():
    print("\n📅 SMART TIMETABLE")
    for day, subjects in timetable.items():
        print(day + ":", ", ".join(subjects))

def notice_board():
    while True:
        print("\n📢 NOTICE BOARD")
        print("1. View Notices")
        print("2. Add Notice")
        print("3. Back")
        choice = input("Choose: ")

        if choice == "1":
            if not notices:
                print("No notices yet.")
            else:
                for n in notices:
                    print("-", n)
        elif choice == "2":
            n = input("Enter notice: ")
            notices.append(n)
            print("Notice added.")
        elif choice == "3":
            break

def exam_countdown():
    print("\n⏳ EXAM COUNTDOWN")
    print("Final exams in 20 days")

def show_progress():
    print("\n📊 SUBJECT PROGRESS")
    for sub, val in progress.items():
        print(f"{sub}: {val}%")

def sports_achievements():
    print("\n🏆 SPORTS ACHIEVEMENTS")
    print("🔴 Red House – Football Champions")
    print("🔵 Blue House – Cricket Winners")
    print("🟢 Green House – Basketball Champions")
    print("🟡 Yellow House – Athletics Winners")
    print("🔴 Red House – Volleyball Champions")
    print("🔵 Blue House – Badminton Winners")

def online_exam():
    print("\n📝 ONLINE EXAM")
    print("Q1: What is 10 + 5 ?")
    ans = input("Your answer: ")
    if ans == "15":
        print("✅ Correct")
    else:
        print("❌ Wrong")

def canteen():
    while True:
        print("\n🍔 CANTEEN MENU")
        print("1. Pizza")
        print("2. Burger")
        print("3. Fries")
        print("4. Popcorn")
        print("5. Ice Cream")
        print("6. Chips")
        print("7. Cookies")
        print("8. Brownie")
        print("9. View Orders")
        print("10. Back")

        ch = input("Choose: ")

        menu_items = {
            "1": "Pizza",
            "2": "Burger",
            "3": "Fries",
            "4": "Popcorn",
            "5": "Ice Cream",
            "6": "Chips",
            "7": "Cookies",
            "8": "Brownie"
        }

        if ch in menu_items:
            orders.append(menu_items[ch])
            print(menu_items[ch], "added to your order.")
        elif ch == "9":
            if orders:
                print("Your orders:", ", ".join(orders))
            else:
                print("No orders yet.")
        elif ch == "10":
            break
        else:
            print("Invalid option.")

# -------- MAIN APP --------

while True:
    print("\n🏫 MEGA SCHOOL SYSTEM (TERMINAL APP)")
    print("1. Smart Timetable")
    print("2. Notice Board")
    print("3. Exam Countdown")
    print("4. Progress Report")
    print("5. Sports Achievements")
    print("6. Online Exam")
    print("7. Canteen")
    print("8. Exit")

    choice = input("Select option: ")

    if choice == "1":
        show_timetable()
    elif choice == "2":
        notice_board()
    elif choice == "3":
        exam_countdown()
    elif choice == "4":
        show_progress()
    elif choice == "5":
        sports_achievements()
    elif choice == "6":
        online_exam()
    elif choice == "7":
        canteen()
    elif choice == "8":
        print("Exiting Mega School App...")
        time.sleep(1)
        break
    else:
        print("Invalid choice. Try again.")


