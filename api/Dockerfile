# Etapa base: dependencias de ejecución y código
FROM python:3.11-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .

# Etapa test: agrega pytest y ejecuta las pruebas unitarias.
# Si una prueba falla, la construcción falla.
FROM base AS test
COPY requirements-dev.txt .
RUN pip install --no-cache-dir -r requirements-dev.txt
COPY tests/ tests/
RUN python -m pytest -q

# Etapa runtime: imagen final, sin herramientas de prueba
FROM base AS runtime
CMD ["python", "app.py"]
