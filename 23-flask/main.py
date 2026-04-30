from flask import Flask, redirect, url_for, render_template
from datetime import datetime

#se crea la aplicacion de flasj
app = Flask(__name__)

#context processor

@app.context_processor
def date_now():
    return {
        'now' : datetime.utcnow()
    }

#endpoints
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/informacion')
@app.route('/informacion/<string:nombre>')
@app.route('/informacion/<string:nombre>/<apellidos>')
def informacion(nombre = None, apellidos = None):

    texto = ""
    if nombre != None and apellidos != None:
        texto = f"Bienvenidos, {nombre} {apellidos}"
    else:
        if nombre != None and apellidos == None:
            texto = f"Bienvenidos, {nombre}"
    
    
    return render_template('informacion.html', texto=texto)

@app.route('/contacto')
@app.route('/contacto/<redireccion>')
def contacto(redireccion = None):

    if redireccion is not None:
        return redirect(url_for('lenguajes'))
    return render_template('contacto.html')

@app.route('/lenguanjes-de-programacion')
def lenguajes():
    return render_template('lenguajes.html')



#para identificar que es un projecto de flask
if __name__ == '__main__':
    #cuando haga un cambio el codigo se reinicie solo el servidor
    app.run(debug=True)

#como correr un servidor en flask?
#abrir consola, abrir carpeta, py main.py , con eso se corre