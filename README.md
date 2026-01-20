# FantasyNerds Microservice

Microservicio independiente para la integración con la API de FantasyNerds.

## Estructura

```
fantasynerds-service/
├── app/
│   ├── config/
│   │   └── settings.py          # Configuración
│   ├── infrastructure/
│   │   └── clients/
│   │       └── fantasynerds_client.py  # Cliente HTTP para FantasyNerds API
│   ├── interface/
│   │   └── http/
│   │       └── controllers/
│   │           └── fantasynerds_controller.py  # Endpoints REST
│   └── main.py                   # Factory de la aplicación Flask
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── README.md
```

## Documentación Swagger

La API incluye documentación interactiva con Swagger UI. Una vez que el servicio esté corriendo, accede a:

**URL:** `http://localhost:8005/api/v1/swagger/`

Desde Swagger UI puedes:
- Ver todos los endpoints disponibles
- Ver los modelos de datos (request/response)
- Probar los endpoints directamente desde el navegador
- Ver ejemplos de respuestas

## Endpoints

- `GET /` - Health check básico
- `GET /api/v1/health` - Health check detallado
- `GET /api/v1/games/<date>` - Obtener juegos para una fecha (YYYY-MM-DD)
- `GET /api/v1/lineups/date/<date>` - Obtener lineups para una fecha (YYYY-MM-DD)
- `GET /api/v1/lineups/game/<game_id>` - Obtener lineups para un juego específico
- `GET /api/v1/depth-charts` - Obtener depth charts de todos los equipos

## Desarrollo Local

1. Copiar `.env.example` a `.env` y configurar las variables:
```bash
cp .env.example .env
```

2. Ejecutar con Docker Compose:
```bash
docker-compose up --build
```

3. O ejecutar directamente con Python:
```bash
pip install -r requirements.txt
python run.py
```

El servicio estará disponible en `http://localhost:8005`

## Ejemplo de Uso

```bash
# Health check
curl http://localhost:8005/api/v1/health

# Obtener lineups para una fecha
curl http://localhost:8005/api/v1/lineups/date/2024-01-15

# Obtener depth charts
curl http://localhost:8005/api/v1/depth-charts

# Acceder a Swagger UI
# Abre en el navegador: http://localhost:8005/api/v1/swagger/
```

## Integración con API Gateway

El API Gateway principal (nba-live) consumirá este servicio a través de HTTP:

```python
# En el API Gateway
response = requests.get("http://fantasynerds-service:8005/api/v1/lineups/date/2024-01-15")
```

## Tecnologías

- **Flask**: Framework web de Python
- **Flask-RESTX**: Extensión para crear APIs REST con documentación Swagger automática
- **Flask-CORS**: Soporte para Cross-Origin Resource Sharing
- **Requests**: Cliente HTTP para consumir la API de FantasyNerds
