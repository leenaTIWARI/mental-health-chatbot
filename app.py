from flask import Flask, render_template, request, jsonify, redirect, session
import sqlite3
import random
import json

app = Flask(__name__)
app.secret_key = "secret123"

# DATABASE
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        user_msg TEXT,
        bot_reply TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS journal(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        note TEXT
    )''')

    conn.commit()
    conn.close()

init_db()

# Emotion Detection
def detect_emotion(msg):
    msg = msg.lower()

    if "sad" in msg:
        return "Sad 😔"
    elif "happy" in msg:
        return "Happy 😊"
    elif "stress" in msg:
        return "Stress 😣"
    elif "angry" in msg:
        return "Angry 😡"
    return "Neutral 🙂"

# Basic Bot Replies
def bot_reply(msg):
    msg = msg.lower()

    if "sad" in msg:
        return "I'm here for you. Better days will come."
    elif "stress" in msg:
        return "Take a deep breath and relax."
    elif "happy" in msg:
        return "That's amazing 😊"
    return "Tell me more."

# ROUTES

@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html", user=session["user"])

@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("INSERT INTO users(username,password) VALUES (?,?)",(u,p))
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("signup.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?",(u,p))
        data = c.fetchone()
        conn.close()

        if data:
            session["user"] = u
            return redirect("/")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"]

    reply = bot_reply(msg)
    emotion = detect_emotion(msg)

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO chats(username,user_msg,bot_reply) VALUES (?,?,?)",
              (session["user"], msg, reply))
    conn.commit()
    conn.close()

    return jsonify({
        "reply": reply,
        "emotion": emotion
    })

@app.route("/journal", methods=["GET","POST"])
def journal():
    if request.method == "POST":
        note = request.form["note"]

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("INSERT INTO journal(username,note) VALUES (?,?)",
                  (session["user"], note))
        conn.commit()
        conn.close()

    return render_template("journal.html")

if __name__ == "__main__":
    app.run(debug=True)