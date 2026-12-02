from marshmallow import Schema, fields

class MailSchema(Schema):
    nombre = fields.String(required=True)
    email = fields.Email(required=True)
    numero = fields.String(required=True)
    mensaje = fields.String()
