from flask import jsonify
from werkzeug.exceptions import HTTPException

def register_error_handlers(app):
    @app.errorhandler(HTTPException)
    def handle_http_exception(e):
        response = e.get_response()
        return jsonify({
            "error": e.name,
            "message": e.description,
            "code": e.code
        }), e.code

    @app.errorhandler(404)
    def handle_404(e):
        return jsonify({
            "error": "Not Found",
            "message": "El recurso solicitado no existe",
            "code": 404
        }), 404

    @app.errorhandler(400)
    def handle_400(e):
        return jsonify({
            "error": "Bad Request",
            "message": "Solicitud incorrecta o malformada",
            "code": 400
        }), 400

    @app.errorhandler(500)
    def handle_500(e):
        return jsonify({
            "error": "Internal Server Error",
            "message": "Ha ocurrido un error en el servidor",
            "code": 500
        }), 500

    @app.errorhandler(Exception)
    def handle_exception(e):
        return jsonify({
            "error": "Unexpected Error",
            "message": str(e),
            "code": 500
        }), 500