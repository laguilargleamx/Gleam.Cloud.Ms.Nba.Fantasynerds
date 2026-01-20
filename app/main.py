"""
Flask application factory for FantasyNerds microservice.
"""
from flask import Flask
from flask_cors import CORS
from flask_restx import Api

from app.config.settings import Config
from app.infrastructure.clients.fantasynerds_client import FantasyNerdsClient
from app.interface.http.controllers.fantasynerds_controller import create_fantasynerds_namespace


def create_app(config_class=Config) -> Flask:
    """
    Create and configure the Flask application.
    
    Args:
        config_class: Configuration class to use
        
    Returns:
        Configured Flask application instance
    """
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Enable CORS for all routes
    CORS(app, resources={r"/*": {"origins": "*"}})
    
    # Initialize FantasyNerds client
    if not config_class.FANTASYNERDS_API_KEY:
        raise ValueError("FANTASYNERDS_API_KEY environment variable is required")
    
    fantasynerds_client = FantasyNerdsClient(
        api_key=config_class.FANTASYNERDS_API_KEY,
        base_url=config_class.FANTASYNERDS_BASE_URL
    )
    
    # Configure API with Swagger
    api = Api(
        app,
        version='1.0.0',
        title='FantasyNerds API',
        description='Microservicio para integración con la API de FantasyNerds. Proporciona endpoints para obtener información sobre juegos, lineups y depth charts de la NBA.',
        doc='/api/v1/swagger/',  # Ruta completa desde la raíz
        prefix='/api/v1'  # Todos los endpoints bajo /api/v1
    )
    
    # Register namespace
    fantasynerds_ns = create_fantasynerds_namespace(api, fantasynerds_client)
    api.add_namespace(fantasynerds_ns)
    
    # Health check at root (with unique endpoint name to avoid conflicts)
    @app.route("/", endpoint="root_info")
    def root():
        return {
            "service": "fantasynerds-service",
            "status": "running",
            "version": "1.0.0",
            "swagger": "/api/v1/swagger/"
        }
    
    return app
