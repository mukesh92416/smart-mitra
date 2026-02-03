from flask import Flask, render_template, request, jsonify
import requests
import wikipedia
import math
import re
import os
import webbrowser

app = Flask(__name__)

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


# ===================================================
#  MATH ENGINE
# ===================================================

def solve_math(q):
    try:
        exp = q.lower()
        exp = exp.replace("calculate","")
        exp = exp.replace("solve","")
        exp = exp.replace("^","**")

        allowed = {
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "pi": math.pi,
            "pow": pow,
            "abs": abs,
            "round": round
        }

        if not re.match(r'^[0-9+\-*/()., a-zA-Z_]+$', exp.strip()):
            return None

        result = eval(exp, {"__builtins__":None}, allowed)

        return f"🧮 Math Result:\n\n{result}"

    except:
        return None


# ===================================================
#  WIKIPEDIA ENGINE WITH LONG MODE
# ===================================================

def wiki_answer(q):

    long = False

    if any(x in q.lower() for x in ["longer","detail","explain more"]):
        long = True
        q = q.lower().replace("longer","").replace("explain more","")

    try:
        sentences = 3
        if long:
            sentences = 8

        result = wikipedia.summary(q, sentences=sentences)

        return "📚 Wikipedia Answer:\n\n" + result

    except:
        return None


# ===================================================
#  LOCAL AI (PCM + CHAT)
# ===================================================

def local_answer(q):

    try:
        payload = {
            "model": "tinyllama:latest",
            "prompt": f"You are Smart Mitra study assistant.\nQuestion: {q}",
            "stream": False
        }

        r = requests.post(OLLAMA_URL, json=payload)
        data = r.json()

        return "🤖 Mitra:\n\n" + data.get("response","")

    except Exception as e:
        return "Local AI Error: " + str(e)


# ===================================================
#  APP OPENER
# ===================================================

import subprocess

def open_app(q):

    q = q.lower().strip()

    # ----- SEARCH COMMAND -----
    if q.startswith("search"):
        query = q.replace("search", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching Google for: {query}"
        return "Tell me what to search."

    # ----- OPEN WEBSITE / DOMAIN -----
    if q.startswith("open") and "." in q:
        site = q.replace("open", "").strip()

        # add https if missing
        if not site.startswith("http"):
            site = "https://" + site

        webbrowser.open(site)
        return f"Opening {site} in your browser..."

    # ----- OPEN LOCAL APP -----
    if q.startswith("open"):
        app_name = q.replace("open", "").strip()

        if not app_name:
            return "Please tell which app to open."

        try:
            subprocess.Popen(f'start "" "{app_name}"', shell=True)
            return f"Opening {app_name}..."

        except:
            try:
                os.system(f'start "" "{app_name}"')
                return f"Opening {app_name}..."
            except:
                return None

    return None
# ===================================================
#  MAIN BRAIN
# ===================================================

def smart_mitra(q, mode):

    # 0) App commands
    appc = open_app(q)
    if appc:
        return appc

    # 1) Math
    m = solve_math(q)
    if m:
        return m

    # 2) Wikipedia Mode
    if mode == "wiki":
        w = wiki_answer(q)
        if w:
            return w
        return "Wikipedia could not find this topic."

    # 3) Local AI
    return local_answer(q)


# ===================================================
#  ROUTES
# ===================================================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(force=True)

    user = data.get("msg","")
    mode = data.get("mode","local")

    reply = smart_mitra(user, mode)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)