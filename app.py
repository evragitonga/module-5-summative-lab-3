from flask import Flask,make_response,jsonify,request
from flask_migrate import Migrate
from config import db,bcrypt
from models import User,Note
from flask_restful import Api,Resource
from schemas import NoteSchema

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///user.db"
app.config["SQLALCHEMY_ECHO"] = True
app.config['SECRET-_KEY'] = 4

db.init_app(app)
bcrypt.init_app(app)

migrate = Migrate(app,db)

api = Api(app)



class Home(Resource):
    def get(self):
        return "Welcome",200
    
class Notes(Resource):
    def get(self):
        notes = Note.query.all()
        return NoteSchema(many=True).dump(notes),200
    
class NoteByID(Resource):
    def get(self,id):
        note = Note.query.get(id)
        if note is None:
            return {"error":"Note not found"},404
        return NoteSchema().dump(note),200
    
class CreateNote(Resource):
    def post(self):
        data = request.get_json(silent=True) or {}
        title = data.get("title")
        content = data.get("content")
        
        if not title or not content:
            return {"error":"title and content are required"},400
        
        user1 = User(
            username="dav",
            email="dav2gmail.com",
            password_hash="djjhhlwu"
            )
        db.session.add(user1)
        db.session.commit()
        
        note = Note(title=title,content=content,user=user1)
        
        db.session.add(note)
        db.session.commit()
        
        return NoteSchema().dump(note),201

class UpdateNote(Resource):
    def patch(self,id):
        note = Note.query.get(id)
        data = request.get_json()
        
        if note is None:
            return {"error":"Note not found"},404
        
        if "title" in data:
            note.title = data['title']
            db.session.commit()
        elif "content" in data:
            note.content = data['content']
            db.session.commit()
        else:
            return {"error":"title or content must be entered"},400
            
        return NoteSchema().dump(note),200
            
            
class DeleteNote(Resource):
    def delete(self,id):
        note = Note.query.get(id)
        if note is None:
            return make_response(jsonify({"error":"Note not found"})),404
        
        db.session.delete(note)
        db.session.commit()
        return NoteSchema().dump(note),200
    

        
api.add_resource(Home,"/")
api.add_resource(Notes,"/notes")
api.add_resource(NoteByID,"/notes/<int:id>")
api.add_resource(CreateNote,"/notes")
api.add_resource(UpdateNote,"/notes/<int:id>")
api.add_resource(DeleteNote,"/notes/<int:id>")
if __name__ == "__main__":
    app.run(port=5555,debug=True)
