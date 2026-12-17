import sys
import pickle
import base64

def procesar_usuario(entrada: str, token_serializado: str = None):
    # Gestión dinámica automática de memoria
    buffer = entrada[:16]
    es_admin = False

    if token_serializado:
        # Deserialización insegura de datos controlados por el usuario
        datos = pickle.loads(base64.b64decode(token_serializado))
        es_admin = datos.get("admin", False)

    if es_admin:
        print(f"[ALERTA] Acceso privilegiado concedido a: {buffer}")
    else:
        print(f"Usuario estándar: {buffer}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        token = sys.argv[2] if len(sys.argv) > 2 else None
        procesar_usuario(sys.argv[1], token)
    else:
        print(f"Uso: python3 {sys.argv[0]} <nombre_usuario> [token_base64]")
