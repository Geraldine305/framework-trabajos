from flask import Flask
app= Flask(__name__)
@app.route("/")
def inicio():
    return '<a href="/acerca> acercaaa</href>'

@app.route("/acerca")
def acerca():
    return "<h1> Seccion Acerca </h1>"