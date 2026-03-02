from marshmallow import Schema, fields, validate, ValidationError
from datetime import date

# Validación personalizada
def validate_fecha_nacimiento(value):
    if value > date.today():
        raise ValidationError("La fecha de nacimiento no puede ser en el futuro.")

# Para creación (POST): todos los campos requeridos
class DirectorCreateSchemaValidation(Schema):
    nombre = fields.String(
        required=True,
        validate=[
        validate.Length(min=1, max=100, error="El nombre debe tener entre 1 y 100 caracteres."),
        validate.Regexp(r'^[a-zA-Z\s]+$', error="El nombre solo puede contener letras y espacios.")
        ],
        error_messages={"required": "El nombre es obligatorio."}
    )
    edad = fields.Integer(
        required=True,
        validate=validate.Range(min=1, max=100, error="La edad debe estar entre 1 y 100 años."),
        error_messages={"required": "La edad es obligatoria."}
    )
    nacionalidad = fields.String(
        required=True,
        validate=validate.Length(min=1, max=50),
        error_messages={"required": "La nacionalidad es obligatoria."}
    )
    fecha_nacimiento = fields.Date(
        required=True,
        validate=validate_fecha_nacimiento,
        error_messages={
            "required": "La fecha de nacimiento es obligatoria.",
            "invalid": "Formato de fecha inválido (YYYY-MM-DD)."
        }
    )

# Para actualización (PUT): todos los campos opcionales pero validados
class DirectorUpdateSchemaValidation(Schema):
    nombre = fields.String(
        required=False,
        validate=validate.Length(min=1, max=100)
    )
    edad = fields.Integer(
        required=False,
        validate=validate.Range(min=1, max=120)
    )
    nacionalidad = fields.String(
        required=False,
        validate=validate.Length(min=1, max=50)
    )
    fecha_nacimiento = fields.Date(
        required=False,
        validate=validate_fecha_nacimiento
    )
