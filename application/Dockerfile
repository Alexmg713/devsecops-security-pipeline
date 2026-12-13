# Imagen base reducida con Python 3.14.
FROM python:3.14-alpine

# Directorio de trabajo dentro del contenedor.
WORKDIR /app

# Evitar archivos compilados y facilitar el registro de eventos.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Crear un usuario sin privilegios administrativos.
RUN addgroup -S appuser && adduser -S -G appuser appuser

# Copiar e instalar las dependencias de la aplicación.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && python -m pip uninstall -y pip

# Copiar únicamente los archivos necesarios.
COPY --chown=appuser:appuser app.py .
COPY --chown=appuser:appuser templates/ templates/

# Ejecutar la aplicación sin privilegios root.
USER appuser

# Documentar el puerto utilizado por Flask.
EXPOSE 5000

# Comprobar periódicamente la disponibilidad del servicio.
HEALTHCHECK --interval=30s --timeout=5s \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3)"

# Iniciar Flask sin activar el modo depuración.
CMD ["python", "-m", "flask", "--app", "app", "run", "--host=0.0.0.0"]
