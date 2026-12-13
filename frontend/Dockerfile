# Etapa 1: compilar el frontend React con Vite
FROM node:22-alpine AS compilacion
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
# Vacío = mismo dominio: las peticiones van a /api/... y Nginx las reparte
ARG VITE_API_URL=""
ENV VITE_API_URL=$VITE_API_URL
RUN npm run build

# Etapa 2: Nginx sirve los archivos estáticos y balancea /api entre las instancias
FROM nginx:stable-alpine
COPY --from=compilacion /app/dist /usr/share/nginx/html
EXPOSE 80
