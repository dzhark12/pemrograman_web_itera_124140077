from marshmallow import Schema, ValidationError, fields, validates_schema, validate


ORDER_STATUSES = ('pending', 'processing', 'completed', 'cancelled')


class CustomerSummarySchema(Schema):
    """Customer fields embedded in an order response."""

    id = fields.Integer(dump_only=True)
    name = fields.String(dump_only=True)
    email = fields.Email(dump_only=True)


class OrderSchema(Schema):
    """Order response schema."""

    id = fields.Integer(dump_only=True)
    customer_id = fields.Integer(required=True)
    customer = fields.Nested(CustomerSummarySchema, dump_only=True)
    item_name = fields.String(required=True, validate=validate.Length(min=1, max=100))
    quantity = fields.Integer(required=True, validate=validate.Range(min=1))
    status = fields.String(validate=validate.OneOf(ORDER_STATUSES))
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class OrderCreateSchema(OrderSchema):
    """Order creation schema."""

    pass


class OrderUpdateSchema(Schema):
    """Schema for partial order updates."""

    customer_id = fields.Integer(validate=validate.Range(min=1))
    item_name = fields.String(validate=validate.Length(min=1, max=100))
    quantity = fields.Integer(validate=validate.Range(min=1))
    status = fields.String(validate=validate.OneOf(ORDER_STATUSES))

    @validates_schema
    def validate_non_empty(self, data, **kwargs):
        if not data:
            raise ValidationError('At least one field must be provided.')
