# Dockerfile para ejecutar lint y tests
FROM python:3.11-slim

WORKDIR /app

# Instala dependencias de sistema si fueran necesarias
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
  && rm -rf /var/lib/apt/lists/*

# Copia archivos de configuración de lint y tests
COPY pyproject.toml ./
COPY .flake8 ./

# Instala pytest y flake8
RUN pip install --no-cache-dir pytest flake8

# Copia el resto del código al contenedor
COPY . .

# Comando por defecto: ejecutar lint + tests
CMD ["bash", "-lc", "flake8 && pytest -q"]
