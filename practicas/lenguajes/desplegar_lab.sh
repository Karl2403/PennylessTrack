#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Uso: $0 <c|python|java|rust>"
    exit 1
fi

LANG_CHOICE="$1"

case "$LANG_CHOICE" in
    c)
        DOCKERFILE="Dockerfile.c"
        SRC_FILE="vuln_c.c"
        IMAGE_NAME="pps-lab-c:1.0"
        CONTAINER_NAME="lab_lenguaje_c"
        EXTRA_FLAGS="--cap-add=SYS_PTRACE --security-opt seccomp=unconfined"
        ;;
    python)
        DOCKERFILE="Dockerfile.python"
        SRC_FILE="app_py.py"
        IMAGE_NAME="pps-lab-python:1.0"
        CONTAINER_NAME="lab_lenguaje_python"
        EXTRA_FLAGS=""
        ;;
    java)
        DOCKERFILE="Dockerfile.java"
        SRC_FILE="AppJava.java"
        IMAGE_NAME="pps-lab-java:1.0"
        CONTAINER_NAME="lab_lenguaje_java"
        EXTRA_FLAGS=""
        ;;
    rust)
        DOCKERFILE="Dockerfile.rust"
        SRC_FILE="main.rs"
        IMAGE_NAME="pps-lab-rust:1.0"
        CONTAINER_NAME="lab_lenguaje_rust"
        EXTRA_FLAGS=""
        ;;
    *)
        echo "[ERROR] Opción no válida: '$LANG_CHOICE'. Usa: c, python, java o rust."
        exit 1
        ;;
esac

if ! command -v docker &> /dev/null || ! docker info &> /dev/null; then
    echo "[ERROR] Docker no está disponible o el demonio no está activo."
    exit 1
fi

if [[ ! -f "$DOCKERFILE" ]]; then
    echo "[ERROR] No se encontró '$DOCKERFILE' en el directorio actual."
    exit 1
fi

if [[ ! -f "$SRC_FILE" ]]; then
    echo "[ERROR] No se encontró el archivo fuente '$SRC_FILE' en el directorio actual."
    exit 1
fi

echo "[1/3] Construyendo imagen $IMAGE_NAME desde $DOCKERFILE..."
docker build -f "$DOCKERFILE" -t "$IMAGE_NAME" .

if docker ps -a --format '{{.Names}}' | grep -Eq "^${CONTAINER_NAME}$"; then
    echo "[2/3] Eliminando contenedor previo ($CONTAINER_NAME)..."
    docker rm -f "$CONTAINER_NAME" > /dev/null
fi

echo "[3/3] Iniciando laboratorio de $LANG_CHOICE en /laboratorio..."
# shellcheck disable=SC2086
docker run --rm -it \
    --name "$CONTAINER_NAME" \
    $EXTRA_FLAGS \
    "$IMAGE_NAME"
