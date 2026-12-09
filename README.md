# Proyecto de Integración Continua – Dos contenedores Docker

[![Travis CI](https://app.travis-ci.com/estevinrosario-Techo/proyecto-integracion-continua.svg?branch=main)](https://app.travis-ci.com/estevinrosario-Techo/proyecto-integracion-continua)
[![GitHub Actions](https://github.com/estevinrosario-Techo/proyecto-integracion-continua/actions/workflows/ci.yml/badge.svg)](https://github.com/estevinrosario-Techo/proyecto-integracion-continua/actions/workflows/ci.yml)

Módulo Énfasis Profesional I (Integración Continua) – Politécnico Grancolombiano.
Autor: Estevin David Suarez Rosario. Tutor: Edward Reyes Corredor.

## Servicios

| Servicio | Tecnología | Puerto | Función |
|----------|------------|--------|---------|
| `api`    | Flask      | 5000 (solo red interna) | Devuelve `{"mensaje": "Hola desde el contenedor API"}` |
| `web`    | Flask + requests | 8000 (publicado) | Consulta la API por el nombre `api` y muestra el mensaje |

## Ejecución local

```bash
docker compose up -d --build --wait
# abrir http://localhost:8000
bash scripts/prueba_integracion.sh
docker compose down
```

## Pruebas unitarias

```bash
docker build --target test ./api
docker build --target test ./web
```

## Herramientas de integración continua

| Herramienta | Archivo | Disparador |
|-------------|---------|-----------|
| Jenkins (local, en contenedor) | `Jenkinsfile`, `jenkins/Dockerfile` | Poll SCM cada 5 min |
| Travis CI | `.travis.yml` | push y pull request |
| CodeShip Pro (referencia) | `codeship-services.yml`, `codeship-steps.yml` | servicio retirado el 31/01/2026 |
| GitHub Actions (reemplazo de CodeShip) | `.github/workflows/ci.yml` | push y pull request |

## Ramas

- `main`: versiones estables (etiquetas `v1.0`, `v2.0`, `v3.0`).
- `develop`: integración.
- `feature/<integrante>-<tarea>`: trabajo individual, se integra por pull request.

Ver el historial en [CHANGELOG.md](CHANGELOG.md).
