#!/bin/bash
#os_realse.sh version=0.2 <6 agosto de 2026 
#Copyright 2026 Ricardo Villar <rvillarbravo@gmail.com>
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

#Reidentificación del sistema Huayra GNU/Linux cuando Debian base es actualizado.
#Instructuvo de uso:
# -Descargar os_release.sh 
# -Dar permisos de ejecucion: chmod +x os_release.sh
# -ejecutar script: ./os_release.sh


set -uo pipefail

OS_RELEASE_URL="https://raw.githubusercontent.com/vieja29/Huayra-about/refs/heads/main/os-release"

if [[ ! -f /etc/apt/sources.list.d/huayra.list && ! -f /etc/apt/sources.list.d/huayra.sources ]]; then
    echo "Tu Distribucion NO parece ser Huayra GNU/Linux (no se encontró repositorio de Huayra)."
    exit 0
fi

echo "Se detectó que tu distribución es Huayra GNU/Linux."

if ! source /etc/os-release; then
    echo "No se pudo leer /etc/os-release"
    exit 1
fi

if [[ "$ID" == "huayra" ]]; then
    echo "Archivo os-release está actualizado."
    exit 0
fi

echo -e "El archivo os-release no contiene la información de Huayra GNU/Linux.\nDescargando os-release de los repositorios de vieja29."

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT

if ! wget -q --timeout=15 -O "$TMP" "$OS_RELEASE_URL"; then
    echo "Error: no se pudo descargar el archivo os-release."
    exit 1
fi

# Validamos que el archivo descargado sea el esperado antes de instalarlo,
# para no pisar /etc/os-release con basura (HTML de error, archivo vacío, etc.)
if ! grep -q '^ID=huayra$' "$TMP"; then
    echo "Error: el archivo descargado no parece un os-release de Huayra válido."
    exit 1
fi

if ! dpkg-divert --list /etc/os-release | grep -q 'diversion of /etc/os-release'; then
    if ! sudo dpkg-divert --add --rename --divert /etc/os-release.debian /etc/os-release; then
        echo "Error: no se pudo aplicar dpkg-divert sobre /etc/os-release."
        exit 1
    fi
fi

if ! sudo cp "$TMP" /etc/os-release; then
    echo "Error: no se pudo copiar el nuevo os-release a /etc/os-release."
    exit 1
fi

echo "os-release actualizado correctamente a Huayra GNU/Linux."
