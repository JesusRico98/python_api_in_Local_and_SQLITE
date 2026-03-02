from marshmallow import Schema, fields, validate, ValidationError

class GeneroCreateSchemaValidation(Schema):
    nombre = fields.String(
        required=True,
        validate=[
            validate.Length(min=2, max=100, error="El nombre debe tener entre 2 y 100 caracteres."),
            validate.Regexp(r'^[a-zA-Z\s]+$', error="El nombre solo puede contener letras y espacios.")
        ],
        error_messages={"required": "El nombre es obligatorio."}
    )
    
class GeneroUpdateSchemaValidation(Schema):
    nombre = fields.String(
        required=True,
        validate=[
            validate.Length(min=2, max=100, error="El nombre debe tener entre 2 y 100 caracteres."),
            validate.Regexp(r'^[a-zA-Z\s]+$', error="El nombre solo puede contener letras y espacios.")
        ],
        error_messages={"required": "El nombre es obligatorio."}
    )