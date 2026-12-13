# Etapa 1: compilar con Maven y Java 21
FROM maven:3.9-eclipse-temurin-21 AS compilacion
WORKDIR /app
COPY pom.xml .
RUN mvn -q dependency:go-offline
COPY src ./src
RUN mvn -q -DskipTests package

# Etapa 2: imagen ligera solo con el JRE y el .jar
FROM eclipse-temurin:21-jre
WORKDIR /app
RUN useradd --system --no-create-home becas
COPY --from=compilacion /app/target/backend.jar app.jar
USER becas
EXPOSE 8080
ENV JAVA_TOOL_OPTIONS="-XX:MaxRAMPercentage=75 -Duser.timezone=America/Mexico_City"
ENTRYPOINT ["java", "-jar", "app.jar"]
