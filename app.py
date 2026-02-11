from flask import Flask, render_template_string

app = Flask(__name__)

# Base HTML Template
def render_page(message, buttons_html=""):
    return render_template_string(f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Valentine's Proposal 💕</title>
        <style>
            body {{
                background-color: #ffd6e8;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                font-family: 'Comic Sans MS', cursive, sans-serif;
                text-align: center;
            }}
            .container {{
                background: #fff0f6;
                padding: 40px;
                border-radius: 25px;
                box-shadow: 0 10px 25px rgba(255, 105, 180, 0.3);
            }}
            h1 {{
                font-size: 32px;
                color: #ff4da6;
            }}
            button {{
                background-color: #ff80bf;
                border: none;
                padding: 12px 25px;
                margin: 10px;
                font-size: 18px;
                border-radius: 30px;
                cursor: pointer;
                color: white;
                transition: 0.3s ease;
            }}
            button:hover {{
                background-color: #ff3399;
                transform: scale(1.1);
            }}
            a {{
                text-decoration: none;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>💖 {message} 💖</h1>
            {buttons_html}
        </div>
    </body>
    </html>
    """)

# 1️⃣ First Page
@app.route("/")
def home():
    buttons = """
    <a href="/page2"><button>oh? </button></a>
    """
    return render_page("HIIIIII BABYYYY QQQQQ", buttons)

# 2️⃣ Second Page
@app.route("/page2")
def page2():
    buttons = """
    <a href="/page3"><button>gane, luoy lng q</button></a>
    """
    return render_page("Lapit nlg Valentines, tas wala ka pa ka date", buttons)

# 3️⃣ Third Page
@app.route("/page3")
def page3():
    buttons = """
    <a href="/yes"><button>Yes</button></a>
    <a href="/no1"><button>No</button></a>
    """
    return render_page("Well milady how would you like to be my date this valentines?", buttons)

# 4️⃣ YES Page
@app.route("/yes")
def yes_page():
    return render_page("yaaaaay ma plan na q heheheh love youuuuu")

# 5️⃣ NO Page 1
@app.route("/no1")
def no1():
    buttons = """
    <a href="/no2"><button>oo mayara kay kadugay simo</button></a>
    """
    return render_page("Ngaa inde hw, May iban lna guro ka date😔", buttons)

# 6️⃣ NO Page 2
@app.route("/no2")
def no2():
    buttons = """
    <a href="/no3"><button>bala kada ya</button></a>
    """
    return render_page("Hambalan tka wait lg gd😔", buttons)

# 7️⃣ NO Page 3
@app.route("/no3")
def no3():
    buttons = """
    <a href="/yes"><button>ok fine</button></a>
    """
    return render_page("Sigeee naaaa plsssss🥺🥺🥺", buttons)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

