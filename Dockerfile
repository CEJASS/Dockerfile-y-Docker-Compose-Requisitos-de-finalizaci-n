# Imagen base de Python
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar codigo fuente de la aplicacion
COPY src/ .

EXPOSE 5000

# Ejecutar la aplicacion Flask
CMD ["python", "app.py"]