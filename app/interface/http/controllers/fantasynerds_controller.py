"""
FantasyNerds API controller with Flask-RESTX.
"""
import logging
from flask_restx import Namespace, Resource, fields
from typing import Dict, Any

from app.infrastructure.clients.fantasynerds_client import FantasyNerdsClient

logger = logging.getLogger(__name__)


def create_fantasynerds_namespace(api, client: FantasyNerdsClient) -> Namespace:
    """
    Create and configure the FantasyNerds namespace.
    
    Args:
        api: Flask-RESTX Api instance
        client: FantasyNerds API client instance
        
    Returns:
        Configured Flask-RESTX Namespace
    """
    ns = Namespace('fantasynerds', description='Endpoints para FantasyNerds API')
    
    # Define models for Swagger documentation
    health_response_model = ns.model('HealthResponse', {
        'status': fields.String(required=True, description='Estado del servicio', example='healthy'),
        'service': fields.String(required=True, description='Nombre del servicio', example='fantasynerds-service')
    })
    
    success_response_model = ns.model('SuccessResponse', {
        'success': fields.Boolean(required=True, description='Indica si la operación fue exitosa', example=True),
        'date': fields.String(description='Fecha de la consulta (YYYY-MM-DD)', example='2024-01-15'),
        'game_id': fields.String(description='ID del juego'),
        'games': fields.List(fields.Raw(), description='Lista de juegos'),
        'data': fields.Raw(description='Datos de la respuesta')
    })
    
    error_response_model = ns.model('ErrorResponse', {
        'success': fields.Boolean(required=True, description='Indica si la operación fue exitosa', example=False),
        'error': fields.String(required=True, description='Mensaje de error')
    })
    
    # Health check endpoint
    @ns.route('/health')
    class Health(Resource):
        @ns.doc('health_check')
        @ns.marshal_with(health_response_model)
        @ns.response(200, 'Servicio saludable')
        def get(self):
            """Health check endpoint para verificar el estado del servicio."""
            return {
                "status": "healthy",
                "service": "fantasynerds-service"
            }
    
    # Games endpoint
    @ns.route('/games/<date>')
    @ns.param('date', 'Fecha en formato YYYY-MM-DD', required=True, example='2024-01-15')
    class Games(Resource):
        @ns.doc('get_games')
        @ns.marshal_with(success_response_model, code=200)
        @ns.marshal_with(error_response_model, code=500)
        @ns.response(200, 'Juegos obtenidos exitosamente')
        @ns.response(500, 'Error al obtener los juegos')
        def get(self, date: str):
            """Obtener juegos para una fecha específica."""
            try:
                games = client.get_games_for_date(date)
                return {
                    "success": True,
                    "date": date,
                    "games": games
                }
            except Exception as e:
                logger.error(f"Error fetching games for date {date}: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e)
                }, 500
    
    # Lineups by date endpoint
    @ns.route('/lineups/date/<date>')
    @ns.param('date', 'Fecha en formato YYYY-MM-DD', required=True, example='2024-01-15')
    class LineupsByDate(Resource):
        @ns.doc('get_lineups_by_date')
        @ns.marshal_with(success_response_model, code=200)
        @ns.marshal_with(error_response_model, code=500)
        @ns.response(200, 'Lineups obtenidos exitosamente')
        @ns.response(500, 'Error al obtener los lineups')
        def get(self, date: str):
            """Obtener lineups para una fecha específica."""
            try:
                lineups = client.get_lineups_by_date(date)
                return {
                    "success": True,
                    "date": date,
                    "data": lineups
                }
            except Exception as e:
                logger.error(f"Error fetching lineups for date {date}: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e)
                }, 500
    
    # Lineups by game endpoint
    @ns.route('/lineups/game/<game_id>')
    @ns.param('game_id', 'ID del juego', required=True, example='12345')
    class LineupsByGame(Resource):
        @ns.doc('get_lineups_for_game')
        @ns.marshal_with(success_response_model, code=200)
        @ns.marshal_with(error_response_model, code=500)
        @ns.response(200, 'Lineups obtenidos exitosamente')
        @ns.response(500, 'Error al obtener los lineups')
        def get(self, game_id: str):
            """Obtener lineups para un juego específico."""
            try:
                lineups = client.get_lineups_for_game(game_id)
                return {
                    "success": True,
                    "game_id": game_id,
                    "data": lineups
                }
            except Exception as e:
                logger.error(f"Error fetching lineups for game {game_id}: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e)
                }, 500
    
    # Depth charts endpoint
    @ns.route('/depth-charts')
    class DepthCharts(Resource):
        @ns.doc('get_depth_charts')
        @ns.marshal_with(success_response_model, code=200)
        @ns.marshal_with(error_response_model, code=500)
        @ns.response(200, 'Depth charts obtenidos exitosamente')
        @ns.response(500, 'Error al obtener los depth charts')
        def get(self):
            """Obtener depth charts para todos los equipos de la NBA."""
            try:
                depth_charts = client.get_depth_charts()
                return {
                    "success": True,
                    "data": depth_charts
                }
            except Exception as e:
                logger.error(f"Error fetching depth charts: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e)
                }, 500
    
    return ns
