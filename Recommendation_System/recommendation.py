import pandas as pd
import os
import time

# ==========================
# Load CSV Files
# ==========================
books = pd.read_csv("books.csv")
movies = pd.read_csv("movies.csv")
songs = pd.read_csv("songs.csv")
food = pd.read_csv("food.csv")
mobiles = pd.read_csv("mobiles.csv")

# ==========================
# Utility Functions
# ==========================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def loading():
    print("\n🤖 Initializing AI Recommendation Engine...\n")

    for i in range(0, 101, 10):
        print(f"Loading... {i}%")
        time.sleep(0.15)

    print("\n✅ System Ready!")
    time.sleep(1)


def header():

    clear()

    print("=" * 60)
    print("        🤖 SMART AI RECOMMENDATION SYSTEM")
    print("=" * 60)


def about():

    header()

    print("""
Version : 1.0

Developed Using
✔ Python
✔ Pandas
✔ CSV Dataset

Recommendation Technique
✔ Content Based Filtering

Features

📚 Book Recommendation
🎬 Movie Recommendation
🎵 Song Recommendation
🍕 Food Recommendation
📱 Mobile Recommendation

""")

    input("Press Enter to return...")


# ==========================
# Recommendation Function
# ==========================

def recommend(data, name):

    header()

    print(f"{name} Categories\n")

    categories = data["Genre"].unique()

    for i, item in enumerate(categories, start=1):
        print(f"{i}. {item}")

    try:

        choice = int(input("\nSelect Category Number : "))

        if choice < 1 or choice > len(categories):
            print("\nInvalid Choice")
            input("\nPress Enter...")
            return

        selected = categories[choice - 1]

    except:
        print("Invalid Input")
        input("Press Enter...")
        return

    print("\n🤖 AI is analyzing your preferences...")
    time.sleep(2)

    result = data[data["Genre"] == selected]

    print("\n" + "-" * 45)
    print(f"Top {name} Recommendations")
    print("-" * 45)

    for index, row in result.iterrows():

        print(f"⭐ {row['Title']}")
        print(f"   Rating : {row['Rating']}")
        print()

    input("Press Enter to continue...")
    

username = input("\nEnter your name : ")

while True:

    header()

    print(f"Welcome, {username} 👋\n")

    print("1. 📚 Books")
    print("2. 🎬 Movies")
    print("3. 🎵 Songs")
    print("4. 🍕 Food")
    print("5. 📱 Mobiles")
    print("6. ℹ About Project")
    print("7. ❌ Exit")

    choice = input("\nEnter Choice : ")

    if choice == "1":
        recommend(books, "Book")

    elif choice == "2":
        recommend(movies, "Movie")

    elif choice == "3":
        recommend(songs, "Song")

    elif choice == "4":
        recommend(food, "Food")

    elif choice == "5":
        recommend(mobiles, "Mobile")

    elif choice == "6":
        about()

    elif choice == "7":

        header()

        print("\n🙏 Thank You For Using")
        print("SMART AI RECOMMENDATION SYSTEM")
        print("\nHave a Nice Day 😊")

        break

    else:

        print("\nInvalid Choice")
        time.sleep(1)