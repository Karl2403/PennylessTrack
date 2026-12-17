#include <stdio.h>
#include <string.h>

void procesar_usuario(const char *entrada) {
    char buffer[16];
    int es_admin = 0;

    // Copia sin comprobación de límites
    strcpy(buffer, entrada);

    if (es_admin != 0) {
        printf("[ALERTA] Acceso privilegiado concedido a: %s\n", buffer);
    } else {
        printf("Usuario estándar: %s\n", buffer);
    }
}

int main(int argc, char *argv[]) {
    if (argc > 1) {
        procesar_usuario(argv[1]);
    } else {
        printf("Uso: %s <nombre_usuario>\n", argv[0]);
    }
    return 0;
}
