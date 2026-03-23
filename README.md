# Práctica 7 - Hola Mundo con Docker y MySQL

Aplicación web **Hola Mundo** desarrollada con **Python (Flask)** que se conecta a una base de datos **MySQL**, todo orquestado con **Docker Compose**.

## Estructura del Proyecto

```
├── src/
│   └── app.py              # Código fuente de la aplicación web
├── docker-compose.yml       # Definición de servicios Docker
├── Dockerfile               # Imagen del servidor de aplicación
├── requirements.txt         # Dependencias de Python
└── README.md
```

## Servicios

| Servicio | Tecnología | Puerto |
|----------|-----------|--------|
| `aplicacion_web` | Python 3.11 + Flask | 8080 → 5000 |
| `mysql_server` | MySQL 8.0 | 3306 (interno) |

## Cómo Ejecutar

1. Clonar el repositorio:
```bash
git clone <url-del-repositorio>
cd Practica-7-Hola-Mundo-con-Docker-y-MySQL
```

2. Levantar los contenedores:
```bash
docker-compose up --build
```

3. Abrir en el navegador:
```
http://localhost:8080
```

## Tecnologías Utilizadas

- Python 3.11
- Flask
- MySQL 8.0
- Docker & Docker Compose
