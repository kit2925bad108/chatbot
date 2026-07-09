from datetime import datetime
import random

def chatbot_response(message):
    msg = message.lower().strip()

    # Greetings
    if any(word in msg for word in ["hi", "hello", "hey", "good morning", "good evening"]):
        return random.choice([
            "Hello! 😊",
            "Hi there!",
            "Hey! How can I help you today?",
            "Welcome! Ask me anything."
        ])

    elif "your name" in msg:
        return "My name is SmartBot."

    elif "my name" in msg:
        return "I don't know your name yet. Tell me!"

    elif "how are you" in msg:
        return random.choice([
            "I'm doing great! 😊",
            "I'm fine. Thanks for asking!",
            "Awesome! Hope you're doing well too."
        ])

    elif "thank" in msg:
        return "You're welcome! 😊"

    # Date & Time
    elif "time" in msg:
        return "Current Time: " + datetime.now().strftime("%I:%M:%S %p")

    elif "date" in msg:
        return "Today's Date: " + datetime.now().strftime("%d-%m-%Y")

    elif "day" in msg:
        return "Today is " + datetime.now().strftime("%A")

    # Programming
    elif "python" in msg:
        return "Python is excellent for readable logic and rapid development."

    elif msg == "c" or "c programming" in msg:
        return "C is powerful for building strong foundational logic, like handling memory in bank management or bus reservation systems."

    elif "java" in msg:
        return "Java is a robust object-oriented programming language."

    elif "c++" in msg:
        return "C++ is widely used for system programming and competitive coding."

    elif "html" in msg:
        return "HTML builds the structure of web pages."

    elif "css" in msg:
        return "CSS styles and formats web pages."

    elif "javascript" in msg:
        return "JavaScript makes web pages interactive."

    elif "sql" in msg:
        return "SQL manages and queries relational databases."

    # Tech & Career
    elif "machine learning" in msg:
        return "Machine Learning enables computers to learn patterns directly from data."

    elif msg == "ai" or "artificial intelligence" in msg:
        return "Artificial Intelligence allows systems to simulate human logic and problem-solving."

    elif "data science" in msg:
        return "Data Science combines programming, statistics, and domain knowledge."

    elif "career" in msg:
        return "Popular tech careers include AI Engineer, ML Engineer, Data Scientist, and Software Developer."

    elif "internship" in msg:
        return "Internships improve your practical skills and strengthen your resume."

    elif "college" in msg:
        return "Focus on practicing your core logic daily and building structured mini-projects."

    elif "project" in msg:
        return "Ideas: Chatbot, Web Scraper, Price Tracker, or an OpenCV Edge Detector."

    # Fun & Preferences
    elif "iron man" in msg or "spider-man" in msg or "mcu" in msg:
        return "Iron Man and Spider-Man definitely have the most advanced and interesting tech in the MCU!"

    elif "joke" in msg:
        return random.choice([
            "Why do programmers hate nature? It has too many bugs! 😂",
            "Why did Python break up with Java? Too many classes! 😄",
            "Debugging: Being the detective in a crime movie where you're also the criminal."
        ])

    elif "motivation" in msg or "motivate" in msg:
        return random.choice([
            "Never stop learning.",
            "Break complex problems down into step-by-step logic.",
            "Small daily improvements lead to big success."
        ])

    elif "weather" in msg:
        return "I can't check live weather without an active internet API connection."

    elif "favorite color" in msg:
        return "Blue is my favorite. 😊"

    elif "favorite food" in msg:
        return "I run on electricity, but I hear pizza is highly rated! 🍕"

    # Help Menu
    elif msg == "help":
        return """
========= COMMANDS =========

Greetings:
  hello | hi | hey
General:
  your name | how are you | thank you
Date & Time:
  time | date | day
Programming:
  c | python | java | c++ | html | css | javascript | sql
AI & Career:
  ai | machine learning | data science
  career | internship | college | project
Fun:
  joke | motivation | weather | favorite color | mcu
Calculator:
  10+20 | 15*8 | 100/5
Exit:
  bye | exit | quit
============================
"""

    elif msg in ["bye", "exit", "quit"]:
        return "Goodbye! Have a productive day. 👋"

    # Calculator Logic
    try:
        allowed = "0123456789+-*/(). "
        if all(ch in allowed for ch in msg) and any(op in msg for op in "+-*/"):
            # eval() calculates the string mathematically
            return f"Answer = {eval(msg)}"
    except:
        pass

    # Fallback response (Fixed syntax error here)
    return "Sorry, I don't understand that. Type 'help'."

def main():
    print("=" * 55)
    print("🤖 SmartBot Chatbot System Online")
    print("Type 'help' for commands.")
    print("Type 'bye' to exit.")
    print("=" * 55)

    while True:
        user = input("\nYou : ")
        
        # Prevent crashing if user just presses Enter
        if not user.strip():
            continue

        response = chatbot_response(user)
        print("Bot :", response)

        if user.lower().strip() in ["bye", "exit", "quit"]:
            break

if __name__ == "__main__":
    main()
