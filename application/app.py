# Importamos Flask y las funciones necesarias.
from flask import Flask, render_template, jsonify

# Inicializamos la aplicación web.
app = Flask(__name__)

@app.after_request
def security_headers(response):
    """Añade cabeceras de seguridad a todas las respuestas HTTP."""

    # Restringir el origen de los recursos y prevenir clickjacking.
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; "
        "frame-ancestors 'none'; base-uri 'self'; "
	"form-action 'self'"

    )

    # Impedir que la aplicación se cargue dentro de un iframe.
    response.headers["X-Frame-Options"] = "DENY"

    # Evitar que el navegador interprete incorrectamente el contenido.
    response.headers["X-Content-Type-Options"] = "nosniff"

    # Evitar compartir información sobre la URL de origen.
    response.headers["Referrer-Policy"] = "no-referrer"

    return response

# Catálogo de productos ficticios para el laboratorio.
PRODUCTOS = [
    {"id": 1, "nombre": "Teclado", "precio": 35},
    {"id": 2, "nombre": "Monitor", "precio": 150},
    {"id": 3, "nombre": "Raton", "precio": 20}
]


@app.get("/")
def index():
    """Muestra el catálogo de productos."""
    return render_template("index.html", productos=PRODUCTOS)


@app.get("/health")
def health():
    """Permite comprobar la disponibilidad de la aplicación."""
    return jsonify({"status": "mantenimiento"}), 200


@app.errorhandler(404)
def not_found(error):
    """Devuelve un error genérico sin revelar detalles internos."""
    return jsonify({"error": "Recurso no encontrado"}), 404


# Ejecutamos la aplicación localmente sin modo depuración.
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
