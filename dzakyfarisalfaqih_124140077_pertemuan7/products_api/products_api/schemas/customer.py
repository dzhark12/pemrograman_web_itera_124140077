from marshmallow import Schema, ValidationError, fields, validates_schema, validate


class CustomerSchema(Schema):
    """Customer response schema."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    email = fields.Email(required=True, validate=validate.Length(max=255))
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class CustomerCreateSchema(CustomerSchema):
    """Customer creation schema."""

    pass


class CustomerUpdateSchema(Schema):
    """Schema for partial customer updates."""

    name = fields.String(validate=validate.Length(min=2, max=100))
    email = fields.Email(validate=validate.Length(max=255))

    @validates_schema
    def validate_non_empty(self, data, **kwargs):
        if not data:
            raise ValidationError('At least one field must be provided.')
