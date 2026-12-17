# Imagen oficial de GCC en Docker Hub
FROM gcc:14-bookworm

# Instalar GDB y binutils para depuración e inspección de memoria
RUN apt-get update && apt-get install -y --no-install-recommends \
    gdb \
    binutils \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /laboratorio

COPY vuln_c.c /laboratorio/vuln_c.c

CMD ["/bin/bash"]
