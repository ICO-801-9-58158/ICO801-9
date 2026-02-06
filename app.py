from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route('/')
def index():
    """Muestra el formulario principal"""
    return render_template('index.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    """Calcula la distancia euclidiana entre dos puntos"""
    try:
        # Obtener los valores del formulario
        x1 = float(request.form.get('x1', 0))
        y1 = float(request.form.get('y1', 0))
        x2 = float(request.form.get('x2', 0))
        y2 = float(request.form.get('y2', 0))
        
        # Calcular la distancia euclidiana
        # d = sqrt((x2-x1)² + (y2-y1)²)
        distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        
        return render_template('index.html', 
                             x1=x1, y1=y1, 
                             x2=x2, y2=y2, 
                             distancia=distancia)
    except ValueError:
        error = "Por favor, ingresa valores numéricos válidos"
        return render_template('index.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)
