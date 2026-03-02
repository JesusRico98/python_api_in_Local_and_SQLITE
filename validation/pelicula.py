from marshmallow import Schema, fields, validate, ValidationError

class PeliculaCreateSchemaValidation(Schema):
    titulo = fields.String(
        required=True,
        validate=[
            validate.Length(min=1, max=100, error="El título debe tener entre 1 y 100 caracteres."),
            validate.Regexp(r'^[a-zA-Z0-9\s]+$', error="El título solo puede contener letras, números y espacios.")
        ],
        error_messages={"required": "El título es obligatorio."}
    )
    anio = fields.Integer(
        required=True,
        validate=validate.Range(min=1900, max=2025, error="La duración debe estar entre 1 y 300 minutos."),
        error_messages={"required": "La duración es obligatoria."}
    )
    clasificacion = fields.String(
        required=True,
        validate=validate.Length(min=1, max=50),
        error_messages={"required": "El género es obligatorio."}
    )
    duracion = fields.Integer(
        required=True,
        validate=validate.Range(min=1, max=300, error="La duración debe estar entre 1 y 300 minutos."),
        error_messages={"required": "La duración es obligatoria."}
    )
    idioma = fields.String(
        required=True,
        validate=validate.Length(min=1, max=50),
        error_messages={"required": "El idioma es obligatorio."}
    )
    poster = fields.String(
        required=True,
        validate=validate.Length(min=1, max=200),
        error_messages={"required": "El poster es obligatorio."}
    )
    director_id = fields.Integer(
        required=True,
        error_messages={"required": "El ID del director es obligatorio."}
    )
    actores = fields.List(
        fields.Integer(),
        required=True,
        error_messages={"required": "Debe especificar al menos un actor."}
    )
    generos = fields.List(
        fields.Integer(),
        required=True,
        error_messages={"required": "Debe especificar al menos un género."}
    )
    

class PeliculaUpdateSchemaValidation(Schema):
    titulo = fields.String(
        required=False,
        validate=validate.Length(min=1, max=100)
    )
    anio = fields.Integer(
        required=False,
        validate=validate.Range(min=1900, max=2025)
    )
    clasificacion = fields.String(
        required=False,
        validate=validate.Length(min=1, max=50)
    )
    duracion = fields.Integer(
        required=False,
        validate=validate.Range(min=1, max=300)
    )
    idioma = fields.String(
        required=False,
        validate=validate.Length(min=1, max=50)
    )
    poster = fields.String(
        required=False,
        validate=validate.Length(min=1, max=200)
    )
    director_id = fields.Integer(
        required=False,
        error_messages={"required": "El ID del director es obligatorio."}
    )
    actores = fields.List(
        fields.Integer(),
        required=False,
        error_messages={"required": "Debe especificar al menos un actor."}
    )
    generos = fields.List(
        fields.Integer(),
        required=False,
        error_messages={"required": "Debe especificar al menos un género."}
    )

