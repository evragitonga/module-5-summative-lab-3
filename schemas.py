from marshmallow import Schema,fields,validate

class NoteSchema(Schema):
    id = fields.Integer(dump_only = True)
    title = fields.String(required=True,validate=validate.Length(min=2,max=50))
    content = fields.String(required=True,validate=validate.Length(min=2,max=600))
    

class UserSchema(Schema):
    id = fields.Integer(dump_only = True)
    username = fields.String(required=True,validate=validate.Length(min=2,max=50))
    email = fields.Email(required=True,validate=validate.Length(min=2,max=100))
    notes = fields.List(fields.Nested(NoteSchema))
    
    
