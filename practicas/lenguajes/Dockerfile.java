# Imagen oficial de Eclipse Temurin (OpenJDK) en Docker Hub
FROM eclipse-temurin:21-jdk

WORKDIR /laboratorio

COPY AppJava.java /laboratorio/AppJava.java

CMD ["/bin/bash"]
