from flask import jsonify

def handle_response(success=True, message="", data=None, code=200):
    
    return jsonify( {
        "success": success,
        "message": message,
        "data": data
    }), code