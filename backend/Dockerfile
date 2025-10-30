# Imagen base
FROM python:3.10

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias y aplicación
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Ejecutar el backend
CMD ["python", "app.py"]
