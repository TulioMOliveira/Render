from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# LOGIN ESTÁTICO (apenas para teste)
USUARIO = "admin"
SENHA = "1234"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        senha = request.form["senha"]

        if usuario == USUARIO and senha == SENHA:
            return redirect(url_for("dashboard"))
        else:
            return "Login inválido"

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run()
