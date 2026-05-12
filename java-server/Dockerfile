# ==========================================
# Etapa 1: Construcción (Build)
# Aquí usamos una imagen pesada que incluye Maven
# ==========================================
FROM maven:3.9.6-eclipse-temurin-17 AS builder
WORKDIR /app

# Copiamos primero el pom.xml y descargamos dependencias
# Esto ayuda a que Docker use su caché y no descargue todo cada vez
COPY pom.xml .
RUN mvn dependency:go-offline

# Copiamos el código fuente y compilamos
COPY src ./src
RUN mvn clean package -DskipTests

# ==========================================
# Etapa 2: Ejecución (Run)
# Usamos una imagen muy ligera que SOLO tiene el JRE (sin Maven)
# ==========================================
FROM eclipse-temurin:17-jre-alpine
WORKDIR /app

# Copiamos el .jar generado en la Etapa 1
COPY --from=builder /app/target/pharma-api-poc-1.0.0-SNAPSHOT.jar app.jar

EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]