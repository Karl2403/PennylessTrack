use std::env;

fn procesar_usuario(entrada: &str) {
    let mut buffer = [0u8; 16];
    let es_admin = false;

    let bytes = entrada.as_bytes();
    let longitud = bytes.len().min(buffer.len());
    
    // Copia segura con verificación de límites en tiempo de compilación/ejecución
    buffer[..longitud].copy_from_slice(&bytes[..longitud]);

    let resultado = String::from_utf8_lossy(&buffer[..longitud]);
    if es_admin {
        println!("[ALERTA] Acceso privilegiado concedido a: {}", resultado);
    } else {
        println!("Usuario estándar: {}", resultado);
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() > 1 {
        procesar_usuario(&args[1]);
    } else {
        println!("Uso: ./main <nombre_usuario>");
    }
}
