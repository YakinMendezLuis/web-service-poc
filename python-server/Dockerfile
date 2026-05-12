# Usamos una imagen oficial y ligera de Python
FROM python:3.11-slim

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos primero los requerimientos para aprovechar la caché de Docker
COPY requirements.txt .

# Instalamos las dependencias sin guardar caché temporal para mantener la imagen ligera
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el archivo de arranque principal
COPY main.py .

# Copiamos toda la carpeta 'app' que contiene nuestra Clean Architecture
COPY app/ ./app/

# Exponemos el puerto que configuramos para FastAPI
EXPOSE 8000

# Comando para arrancar el servidor
ENTRYPOINT ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]