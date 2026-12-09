import unittest
from application.app import app


class TestApplication(unittest.TestCase):
    """Pruebas funcionales y de configuración segura."""

    def setUp(self):
        """Prepara un cliente de pruebas sin iniciar el servidor."""
        self.client = app.test_client()

    def test_index(self):
        """Comprueba que el catálogo responde correctamente."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Teclado", response.data)

    def test_health(self):
        """Comprueba la disponibilidad de la aplicación."""
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_not_found(self):
        """Verifica que los errores 404 no revelan detalles internos."""
        response = self.client.get("/no-existe")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(
            response.get_json(),
            {"error": "Recurso no encontrado"}
        )

    def test_debug_disabled(self):
        """Comprueba que el modo depuración está desactivado."""
        self.assertFalse(app.debug)
    def test_security_headers(self):
        """Verifica las cabeceras de seguridad HTTP."""

        # Comprobar respuestas normales y de error.
        for path in ("/", "/health", "/no-existe"):
            with self.subTest(path=path):
                response = self.client.get(path)

                # Comprobar la politica CSP actualizada.
                self.assertEqual(
                    response.headers.get("Content-Security-Policy"),
                    "default-src 'self'; object-src 'none'; "
                    "frame-ancestors 'none'; base-uri 'self'; "
                    "form-action 'self'"
                )

                # Comprobar la proteccion contra clickjacking.
                self.assertEqual(
                    response.headers.get("X-Frame-Options"), "DENY"
                )

                # Impedir interpretaciones incorrectas del contenido.
                self.assertEqual(
                    response.headers.get("X-Content-Type-Options"), "nosniff"
                )

                # Comprobar la privacidad de la navegacion.
                self.assertEqual(
                    response.headers.get("Referrer-Policy"), "no-referrer"
                )


if __name__ == "__main__":
    unittest.main()
