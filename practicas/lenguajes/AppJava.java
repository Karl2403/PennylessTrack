public class AppJava {
    public static void procesarUsuario(String entrada) {
        char[] buffer = new char[16];
        boolean esAdmin = false;

        // Copia controlada dentro de la JVM
        for (int i = 0; i < entrada.length(); i++) {
            buffer[i] = entrada.charAt(i);
        }

        if (esAdmin) {
            System.out.println("[ALERTA] Acceso privilegiado concedido a: " + new String(buffer));
        } else {
            System.out.println("Usuario estándar: " + new String(buffer));
        }
    }

    public static void main(String[] args) {
        if (args.length > 0) {
            procesarUsuario(args[0]);
        } else {
            System.out.println("Uso: java AppJava <nombre_usuario>");
        }
    }
}
