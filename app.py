from flask import Flask, request,render_template,redirect,url_for,make_response

app = Flask(__name__)

@app.route("/")
def index():
    visitas = request.cookies.get("visitas")

    if visitas:
        visitas = int(visitas) + 1
    else:
        #primera visita
        visitas = 1

    response = make_response(render_template('index.html',visitas = visitas))
    response.set_cookie('visitas',str(visitas), max_age=60*60*24*7)
    return response

@app.route("/eliminar_cookie")
def eliminar_cookie():
    response = make_response(redirect(url_for('index')))
    response.set_cookie('visitas','',max_age=0)
    return response

if __name__ == "__main__":
    app.run(debug=True)