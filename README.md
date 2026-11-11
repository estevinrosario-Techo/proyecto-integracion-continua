# Proyecto de integración continua: Entrega 1

Dos contenedores Docker (api y web) que se comunican en una red interna de Docker Compose.

## Ejecución

    docker compose up --build

## Validación

1. En otra terminal: docker ps
2. Abra http://localhost:8000. Debe aparecer: El contenedor web recibió: Hola desde el contenedor API
