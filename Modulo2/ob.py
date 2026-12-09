from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/s">Suma</a>
    <br>
    <a href="/r">Resta</a>
    <br>
    <a href="/m">Multiplicacion</a>
    <br>
    <a href="/d">Division</a>"""
@app.route("/s")
def s():
    n1=60
    n2=7
    r=n1+n2
    return f"""<h1>Suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} + {n2} = {r}</h1>
    """
@app.route("/r")
def r():
    n1=67
    n2=0
    r=n1-n2
    return f"""<h1>Resta de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} - {n2} = {r}</h1>
    """
@app.route("/m")
def m():
    n1=67
    n2=1
    r=n1*n2
    return f"""<h1>Multiplicacion de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} x {n2} = {r}</h1>
    """
@app.route("/d")
def d():
    n1=124
    n2=2
    r=n1/n2
    return f"""<h1>division de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} / {n2} = {r}</h1>
    """
