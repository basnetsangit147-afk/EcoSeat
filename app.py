from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/travel")
def travel():
    return render_template("travel.html")

@app.route("/festivals")
def festivals():
    return render_template("festivals.html")

@app.route("/public")
def public():
    return render_template("public.html")

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
