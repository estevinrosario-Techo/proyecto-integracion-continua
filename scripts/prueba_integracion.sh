#!/usr/bin/env bash
# Prueba de extremo a extremo: consulta el servicio web desde su propio
# contenedor y verifica que muestre el mensaje que devuelve la API.
set -euo pipefail

ESPERADO="${ESPERADO:-Hola desde el contenedor API}"

RESPUESTA=$(docker compose exec -T web python -c \
  "import urllib.request; print(urllib.request.urlopen('http://localhost:8000/', timeout=5).read().decode())")

echo "Respuesta del servicio web: ${RESPUESTA}"

if echo "${RESPUESTA}" | grep -q "${ESPERADO}"; then
  echo "PRUEBA DE INTEGRACION SUPERADA"
else
  echo "PRUEBA DE INTEGRACION FALLIDA: se esperaba '${ESPERADO}'" >&2
  exit 1
fi
