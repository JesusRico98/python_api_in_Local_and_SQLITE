from flask import jsonify

def handle_response(success: bool, message: str, data=None):
    response = {
        "success": success,
        "message": message,
        "data": data
    }
    # Opcional: agregar código HTTP si lo deseas manejar desde aquí
    return jsonify(response)
