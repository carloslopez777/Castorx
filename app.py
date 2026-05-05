from flask import Flask, render_template, request
from entidades.numero import Numero

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sorteo")
def sorteo():
    return render_template("sorteo.html", resultado = None)
    
@app.route("/sorteos_castor", methods={"POST"})
def sorteos_castor():
    try:
        premio = int(request.form.get("value"))
        
        num1 = int(request.form.get("value1"))
        
        num2 = int(request.form.get("value2"))
        
        num3 = int(request.form.get("value3"))
        
        numero = Numero(premio, num1, num2, num3)
        
        if num1 and num2 and num3 <= 100:
            numero_ganador = numero.numero_ganador()
            cantidad_obtenida = numero.porcentaje_premio()
            
            return render_template("sorteo.html", numero_ganador = numero_ganador, cantidad_obtenida = cantidad_obtenida,
                                   validate = None)
        else:
            return render_template("sorteo.html", validate = "El número debe ser entre 1 y 100")
    except(ValueError):
        return render_template("sorteo.html", numero_ganador = None)

if __name__ == "__main__":
    app.run(debug = True)