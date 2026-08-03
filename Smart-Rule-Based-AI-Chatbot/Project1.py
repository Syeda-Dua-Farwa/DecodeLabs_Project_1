from urllib import response
import random
import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox
import time
import threading
import speech_recognition as sr
import pyttsx3
from PIL import Image
# ================= AI MEMORY =================

user_name = ""
favorite_color = ""
message_count = 0
def close_app():
    app.destroy()

jokes = [

"Why do programmers love Python? Because it's easy to learn! 😂",

"Why did the computer catch a cold? It left Windows open! 😂",

"Why was the Java developer sad? Because he didn't get a class! 😂"

] 
facts = [

"Machine Learning is a subset of AI.",

"Python is the most popular AI language.",

"AI is used in self-driving cars.",

"Chatbots use Natural Language Processing."

]

# ================= VOICE SYSTEM =================

engine = pyttsx3.init()

engine.setProperty(
    "rate",
    160
)
def typing_animation():

    add_bot_message("🤖 Typing...")

    app.after(
        300,
        lambda: chat_area.winfo_children()[-1].configure()
    )

def speak(text):

    engine.say(text)
    engine.runAndWait()



# FIRST define process_voice

def process_voice(text):

    add_user_message(text)

    response = chatbot_response(text)

    add_bot_message(response)

    speak(response)


    if text.lower().strip() in ["bye", "exit", "quit"]:

        app.after(
            2000,
            close_app
        )



# THEN define listen_voice

def listen_voice():

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            app.after(
                0,
                lambda: add_bot_message("🎤 Listening...")
            )

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=5
            )


        text = recognizer.recognize_google(audio)

        text = text.lower().strip()

        print("Voice detected:", text)


        app.after(
            0,
            lambda: process_voice(text)
        )


    except sr.UnknownValueError:

        app.after(
            0,
            lambda: add_bot_message(
                "Sorry ❌ I could not understand your voice."
            )
        )
def chatbot_response(text):

    global user_name

    text = text.lower().strip()

# remove punctuation
    text = text.replace(".", "")
    text = text.replace("?", "")
    text = text.replace("!", "")


    if "my name is" in text:

        user_name = text.replace("my name is","").strip().title()

        return f"Nice to meet you {user_name} 😊" + "\n" + "How can I assist you today?"
                 



    elif text in ["hi","hello","hey","hey bot","good morning","good evening"]:

        if user_name:
            return f"Hello {user_name} 👋 Welcome back!"
        else:
            return "Hello 👋 May I know your name?"

    elif "my favorite color is" in text:

        global favorite_color

        favorite_color = text.replace(
            "my favorite color is",
            ""
    ).strip().title()

        return f"{favorite_color} is a beautiful color! 😊"

    elif "favorite color" in text:

        if favorite_color:

            return f"Your favorite color is {favorite_color}. 🎨"

        else:

            return "You haven't told me your favorite color yet."
    elif text.startswith("calculate"):

        try:

            expression = text.replace("calculate", "").strip()

            answer = eval(expression)

            return f"Answer = {answer}"

        except:

            return "Invalid calculation."

    elif "what is my name" in text:

        if user_name:
            return f"Your name is {user_name} 😊"
        else:
            return "You have not told me your name yet."



    elif "how are you" in text:

        return "I am running perfectly 🤖"



    elif "time" in text:

        return "🕒 Current time: " + datetime.now().strftime("%I:%M %p")



    elif "date" in text:

        return "📅 Today's date: " + datetime.now().strftime("%d %B %Y")



    elif "who are you" in text or "your name" in text:

        return f"""
🤖 Smart Rule-Based AI Chatbot

Version : 2.0

Developer : Dua

Technology Used:
• Python
• CustomTkinter
• SpeechRecognition
• pyttsx3

Features:
✔ Rule-Based AI
✔ Voice Commands
✔ Text-to-Speech
✔ Calculator
✔ AI Facts
✔ Jokes
✔ Favorite Color Memory
✔ Dark/Light Theme
✔ Quick Command Buttons

Messages Exchanged : {message_count}
"""

    elif "python" in text:

        return "Python is one of the most popular programming languages for AI and Machine Learning."

    elif "ai" in text:

        return "AI stands for Artificial Intelligence."

    elif "college" in text:

        return "College is a great place to learn and grow."

    elif "thank" in text:

        return "You're welcome! 😊"

    elif "joke" in text:

         return random.choice(jokes)

    elif "motivate" in text:

        return "💪 Believe in yourself. Every expert was once a beginner."

    elif "fact" in text:

        return random.choice(facts)

    elif "happy" in text:

        return "😊 That's wonderful! Keep smiling."

    elif "sad" in text:

        return "❤️ Don't worry. Better days are coming."    

    elif any(word in text for word in ["help","menu","commands","options"]):

        return """📋 AVAILABLE COMMANDS

👋 Greetings
Hello
Hi

👤 Profile
My name is ...

🤖 About
Who are you?

💻 AI
AI
Python

😂 Fun
Joke
Fact
Motivate

🕒 Utilities
Time
Date

🙏 Others
Thank You

🚪 Exit
Bye
"""


    elif text in ["bye","exit","quit"]:

        return f"""
Goodbye {user_name} 👋

Messages Exchanged : {message_count}

Thank you for chatting.
"""



    else:

        return """❌ I don't understand.

Type 'help' to see available commands."""




# ================= GUI =================


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


app = ctk.CTk()

app.title("Smart Rule-Based AI Chatbot")
app.iconbitmap( r"logo.ico")

app.geometry("600x850")

bg_image = ctk.CTkImage(
    light_image=Image.open("back2.png"),
    dark_image=Image.open("back2.png"),
    size=(600,800)
)
background = ctk.CTkLabel(
    app,
    image=bg_image,
    text=""
)

background.place(
    x=0,
    y=0,
    relwidth=1,
    relheight=1
)

# Header

header = ctk.CTkLabel(
    app,
    text="🤖 Smart AI Chatbot" ,
    font=("Arial",26,"bold")
)

header.pack(pady=15)
status = ctk.CTkLabel(
    app,
    text="🟢 Online",
    text_color="#25D366",
    font=("Segoe UI", 12)
)

status.pack(pady=(0,10))

line = ctk.CTkFrame(
    app,
    height=2,
    fg_color="#2A3942"
)

line.pack(fill="x", padx=15, pady=(0,5))

# Chat Area

chat_area = ctk.CTkScrollableFrame(
    app,
    width=520,
    height=400,
    fg_color="transparent"
)

chat_area.pack(
    padx=20,
    pady=10
)




# ================= BUBBLES =================


def add_user_message(text):

    bubble = ctk.CTkFrame(
        chat_area,
        fg_color="#25D366",
        corner_radius=20
    )


    bubble.pack(
        anchor="e",
        padx=10,
        pady=5
    )


    ctk.CTkLabel(
        bubble,
        text=f"{text}\n\n{datetime.now().strftime('%I:%M %p')} ✓✓",
        text_color="white",
        font=("Segoe UI", 14),
        wraplength=380
    ).pack(
        padx=18,
        pady=12
    )
    chat_area._parent_canvas.yview_moveto(1.0)



def add_bot_message(text):


    bubble = ctk.CTkFrame(
        chat_area,
        fg_color="#202C33",
        corner_radius=20
    )


    bubble.pack(
        anchor="w",
        padx=10,
        pady=5
    )


    ctk.CTkLabel(
        bubble,
        text=f"{text}\n\n{datetime.now().strftime('%I:%M %p')}",
        text_color="white",
        font=("Segoe UI", 14),
        wraplength=380
    ).pack(
        padx=15,
        pady=8
    )
    

    chat_area._parent_canvas.yview_moveto(1.0)



# Welcome

add_bot_message(
"""Hello 👋

Welcome to Smart Rule-Based AI Chatbot.

I'm your AI assistant.

Please tell me your name."""
)





# ================= SEND =================


def send_message():

    user = entry.get()
    global message_count

    message_count += 1

    if user == "":
        return


    add_user_message(user)

    entry.delete(
        0,
        "end"
    )
    entry.focus()

    add_bot_message("🤖 Typing...")

    reply = chatbot_response(user)

    app.after(
    1000,
    lambda: (
        chat_area.winfo_children()[-1].destroy(),
        add_bot_message(reply)
    )
)


    # Close application for exit commands
    if user.lower().strip() in ["bye", "exit", "quit"]:

        app.after(
            2000,
            close_app
        )
# ================= INPUT =================


input_frame = ctk.CTkFrame(
    app,
    fg_color="#1F2C34"
)

input_frame.pack(
    fill="x",
    padx=20,
    pady=(5,3)
)



entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Type your message...",
    height=42,
    corner_radius=20,
    fg_color="#2A3942",
    border_width=0,
    text_color="white"
)
entry.pack(
    side="left",
    expand=True,
    fill="x",
    padx=10,
    pady=10
)




ctk.CTkButton(
    input_frame,
    text="➤",
    command=send_message,
    width=45,
    height=42,
    corner_radius=20,
    fg_color="#25D366",
    hover_color="#1FAA59",
).pack(
    side="right",
    padx=10
)
entry.bind(
    "<Return>",
    lambda event: send_message()
)
footer = ctk.CTkLabel(
    app,
    text="© 2026 Dua | Smart Rule-Based AI Chatbot",
    text_color="gray",
    font=("Segoe UI", 15)
)

footer.place(
    relx=0.5,
    rely=0.985,
    anchor="s"
)
bottom_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

bottom_frame.pack(fill="x", pady=5)

# ================= VOICE BUTTON =================

mic_button = ctk.CTkButton(
    input_frame,
    text="🎤 ",
    width=45,
    height=42,
    corner_radius=20,
    command=lambda: threading.Thread(
        target=listen_voice,
        daemon=True
    ).start()
)

mic_button.pack(
    side="right",
    padx=5
)

def quick(text):

    entry.delete(0,"end")
    entry.insert(0,text)
    send_message()

# ================= QUICK BUTTONS =================

button_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

button_frame.pack(pady=(0,2))

buttons = [
    "Hello", "Help", "Time", "Date",
    "Joke", "Fact", "Python", " Exit"
]

for i, txt in enumerate(buttons):

    row = i // 4
    col = i % 4

    btn = ctk.CTkButton(
        button_frame,
        text=txt,
        width=110,
        command=lambda x=txt: quick(x)
    )

    btn.grid(
        row=row,
        column=col,
        padx=5,
        pady=5
    )






# Clear Chat

def clear_chat():

    for widget in chat_area.winfo_children():

        widget.destroy()


# Theme Switch

def change_theme():

    if ctk.get_appearance_mode()=="Dark":
        ctk.set_appearance_mode("light")

    else:
        ctk.set_appearance_mode("dark")



ctk.CTkButton(
    bottom_frame,
    text="🗑 Clear Chat",
    command=clear_chat
).pack(side="left", padx=10)

ctk.CTkButton(
    bottom_frame,
    text="🌙 Theme",
    command=change_theme
).pack(side="right", padx=10)


footer = ctk.CTkLabel(
    app,
    text="© 2026 Dua | Smart Rule-Based AI Chatbot",
    text_color="gray",
    font=("Segoe UI", 15)
)

footer.place(
    relx=0.5,
    rely=0.985,
    anchor="s"
)
app.mainloop()