# Historial de cambios

Formato basado en *Keep a Changelog* y versionado semántico.

## [3.0.0] – Entrega 3 (semana 7)
### Añadido
- Pruebas unitarias con pytest para `api` y `web` (etapa `test` en cada Dockerfile).
- Ruta `/salud` en ambos servicios y `healthcheck` en `docker-compose.yml`.
- `scripts/prueba_integracion.sh`, compartido por Jenkins, Travis y GitHub Actions.
- `.travis.yml` para Travis CI.
- `codeship-services.yml` y `codeship-steps.yml` (CodeShip Pro, referencia).
- `.github/workflows/ci.yml` como reemplazo funcional de CodeShip.
- Insignias de estado en el README.
### Cambiado
- Jenkinsfile: nueva etapa de pruebas unitarias, `up --wait` en lugar de `sleep 5`, `pollSCM` declarado en el archivo.
- Servicio web: responde 503 con un mensaje claro si la API no está disponible; URL de la API configurable con `API_URL`.
- Dockerfile en varias etapas (`base`, `test`, `runtime`).

## [2.0.0] – Entrega 2 (semana 5)
### Añadido
- `jenkins/Dockerfile`: imagen de Jenkins con cliente de Docker y Compose.
- `Jenkinsfile` con etapas Checkout, Build, Deploy y Test.
- Estrategia de ramas `main` / `develop` / `feature/*`.

## [1.0.0] – Entrega 1 (semana 3)
### Añadido
- Servicio `api` (Flask) y servicio `web` (Flask + requests).
- Dockerfile para cada servicio y `docker-compose.yml`.
- `.gitattributes` para fijar el fin de línea.
