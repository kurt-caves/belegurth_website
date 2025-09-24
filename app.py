from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
@app.route("/belegurth")
def belegurth():
    return render_template("belegurth.html")

if __name__ == "__main__":
    app.run()
