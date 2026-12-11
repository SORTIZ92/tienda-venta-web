from flask import Flask, render_template

app = Flask(__name__)

# Lista de productos con categoría y descripción corta
productos = [
    {"nombre": "Cafe de Grano", "descripcion": "Espresso doble recién molido", "precio": 5000, "imagen": "cafe.webp", "categoria": "Cafés y Tés"},
    {"nombre": "Te Organico", "descripcion": "Infusión natural de hojas seleccionadas", "precio": 3500, "imagen": "teorganico.webp", "categoria": "Cafés y Tés"},
    {"nombre": "Te Celestial", "descripcion": "Mezcla suave de hierbas aromáticas", "precio": 1500, "imagen": "teorganico.webp", "categoria": "Cafés y Tés"},
    {"nombre": "Muffin Arandano", "descripcion": "Horneado del día con arándanos frescos", "precio": 1500, "imagen": "muffi.webp", "categoria": "Pastelería"},
    {"nombre": "Torta Tres Leches", "descripcion": "Bizcocho esponjoso con merengue suave", "precio": 3800, "imagen": "muffi.webp", "categoria": "Pastelería"},
    {"nombre": "Jugo Natural Frambuesa", "descripcion": "Pulpa 100% natural sin azúcar añadida", "precio": 3200, "imagen": "teorganico.webp", "categoria": "Jugos"},
    {"nombre": "Sándwich Ave Palta", "descripcion": "En pan ciabatta artesanal tibio", "precio": 4500, "imagen": "cafe.webp", "categoria": "Sándwiches"}
]

@app.route('/')
def home():
    # Extrae automáticamente las categorías únicas manteniendo el orden
    categorias = list(dict.fromkeys(p["categoria"] for p in productos))
    return render_template('index.html', lista=productos, categorias=categorias)

if __name__ == '__main__':
    app.run(debug=True)
