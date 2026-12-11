# apar ejecutar Abre tu navegador.Escribe localhost:5000 en la barra de direcciones.

from flask import Flask, render_template

app = Flask(__name__)

# Lista de productos organizada por categorías
productos = [
    {"nombre": "Cafe de Grano", "precio": 5000, "imagen": "cafe.webp", "categoria": "Cafés y Tés"},
    {"nombre": "Te Organico", "precio": 3500, "imagen": "teorganico.webp", "categoria": "Cafés y Tés"},
    {"nombre": "Te Celestial", "precio": 1500, "imagen": "teorganico.webp", "categoria": "Cafés y Tés"},
    {"nombre": "Muffin Arandano", "precio": 1500, "imagen": "muffi.webp", "categoria": "Pastelería"},
    {"nombre": "Torta Tres Leches", "precio": 3800, "imagen": "muffi.webp", "categoria": "Pastelería"},
    {"nombre": "Jugo Natural Frambuesa", "precio": 3200, "imagen": "teorganico.webp", "categoria": "Jugos"},
    {"nombre": "Sándwich Ave Palta", "precio": 4500, "imagen": "cafe.webp", "categoria": "Sándwiches"}
]

@app.route('/')
def home():
    # Extrae automáticamente las categorías únicas manteniendo el orden
    categorias = list(dict.fromkeys(p["categoria"] for p in productos))
    return render_template('index.html', lista=productos, categorias=categorias)

if __name__ == '__main__':
    app.run(debug=True)
