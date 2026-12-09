# Ejemplo de análisis estático, no una aplicación desplegable.
FROM python:3.14-slim
WORKDIR /app
RUN groupadd -r appuser && useradd -r -g appuser appuser
COPY --chown=appuser:appuser . /app
USER appuser
EXPOSE 5000
HEALTHCHECK --interval=30s --timeout=5s \
    CMD python -c "import socket; socket.create_connection(('127.0.0.1', 5000), 3).close()"
CMD ["python", "app.py"]
