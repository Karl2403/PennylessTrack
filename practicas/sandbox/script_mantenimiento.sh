#!/usr/bin/env bash
# SCRIPT SIMULADO (ejercicio). Solo toca el directorio personal del sandbox ($HOME).
echo "[SIM] Inicio del script de mantenimiento. HOME=$HOME"
echo "[SIM] Acción declarada 1: modificar una copia del archivo de prueba"
echo "linea añadida por el script simulado" >> "$HOME/documento_importante.txt"
echo "[SIM] Acción declarada 2: crear marcador de persistencia"
touch "$HOME/.malware_persistente"
echo "[SIM] Acción declarada 3 (RED, FICTICIA): intentaría conectar a 203.0.113.10:443 -- NO se envía ninguna petición"
echo "[SIM] Fin."
