from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>One little question 👀</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0; min-height: 100vh; display: grid; place-items: center;
      padding: 24px; font-family: system-ui, sans-serif;
      background: linear-gradient(145deg, #111827, #312e81);
      color: white;
    }
    main {
      width: min(100%, 420px); padding: 30px 24px; border-radius: 24px;
      background: rgba(255,255,255,.10); border: 1px solid rgba(255,255,255,.2);
      box-shadow: 0 18px 60px #0005; text-align: center;
    }
    h1 { font-size: 27px; margin: 0 0 12px; }
    p { color: #e0e7ff; }
    input {
      width: 100%; padding: 15px; margin: 14px 0;
      border: 0; border-radius: 12px; font-size: 16px;
    }
    button {
      width: 100%; padding: 15px; border: 0; border-radius: 12px;
      background: #c4b5fd; color: #1e1b4b; font-size: 16px;
      font-weight: 700; cursor: pointer;
    }
    .answer { margin-top: 20px; font-size: 20px; font-weight: 700; }
  </style>
</head>
<body>
  <main>
    <h1>Hey you 😂</h1>
    <p>What's your favourite word? 👀</p>
    <form method="post">
      <input name="word" maxlength="80" placeholder="Type your word here..." required>
      <button type="submit">Send my answer ✨</button>
    </form>
    {% if answer %}
      <div class="answer">Your favourite word is: “{{ answer }}” 🤧</div>
      <p>Thanks for answering!</p>
    {% endif %}
  </main>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    answer = request.form.get("word", "").strip() if request.method == "POST" else ""
    return render_template_string(PAGE, answer=answer)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
