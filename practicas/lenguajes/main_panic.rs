use std::env;

fn procesar_usuario(entrada: &str) {
    let mut buffer = [0u8; 16];
    let bytes = entrada.as_bytes();
    // SIN control: se asigna directamente en un bucle
    for i in 0..bytes.len() {
        buffer[i] = bytes[i];
    }
    println!("Usuario estándar: {}", String::from_utf8_lossy(&buffer));
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() > 1 {
        procesar_usuario(&args[1]);
    }
}
