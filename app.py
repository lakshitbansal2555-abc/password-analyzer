from flask import Flask, render_template, request
from password_checker import check_password

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    strength = ""
    color = ""
    suggestions = []

    if request.method == "POST":
        password = request.form["password"]
        strength, color, suggestions = check_password(password)

    return render_template(
        "index.html",
        strength=strength,
        color=color,
        suggestions=suggestions
    )

if __name__ == "__main__":
    app.run(debug=True)