from flask import Flask, render_template

app = Flask(__name__, template_folder="../Front-End")

@app.route("/")
def acceuil():
    return render_template("acceuil.html")

@app.route("/profil")
def profil():
    return render_template("profil.html")

@app.route("/tickets")
def tickets():
    return render_template("tickets.html")

@app.route("/machine_virtuelle")
def machine_virtuelle():
    return render_template("machine_virtuelle.html")

@app.route("/connection")
def connection():
    return render_template("connection.html")
