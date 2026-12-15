from flask import Flask,make_response,jsonify,request,session
from flask_migrate import Migrate
from config import db,bcrypt
from models import User,Note
from flask_restful import Api,Resource
from schemas import NoteSchema,UserSchema

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///user.db"
app.config["SQLALCHEMY_ECHO"] = True
app.config['SECRET_KEY'] = "4"

db.init_app(app)
bcrypt.init_app(app)

migrate = Migrate(app,db)

api = Api(app)

@app.before_request
def is_logged():
    if request.endpoint == "/" or request.endpoint == "login" or request.endpoint == "signup":
        return
    
    if not session.get("user_id"):
        return jsonify({"error":"unauthorized"}),401


class Home(Resource):
    def get(self):
        return "Welcome",200
    
class Notes(Resource):
    def get(self):
        user_id = session.get("user_id")
        notes = Note.query.filter_by(user_id=user_id)
        return NoteSchema(many=True).dump(notes),200
    
class NoteByID(Resource):
    def get(self,id):
        user_id = session.get("user_id")
        user = User.query.get(user_id)
        for x in user.notes:
            if x.id == id:
                return NoteSchema().dump(x),200
        return {"error":"Note not found"},404
        
        
    
class CreateNote(Resource):
    def post(self):
        data = request.get_json(silent=True) or {}
        title = data.get("title")
        content = data.get("content")
        user_id = session.get("user_id")
        user = User.query.get(user_id)
        
        if not title or not content:
            return {"error":"title and content are required"},400
        
        note = Note(title=title,content=content,user=user)
        
        db.session.add(note)
        db.session.commit()
        
        return NoteSchema().dump(note),201

class UpdateNote(Resource):
    def patch(self,id):
        user_id = session.get("user_id")
        user = User.query.get(user_id)
        data = request.get_json(silent=True) or {}
        for note in user.notes:
            if note.id == id:
                if "title" not in data and "content" not in data:
                    return {"error":"title or content must be entered"},400
                if "title" in data:
                    note.title = data.get("title")
                    
                if "content" in data:
                    note.content = data.get('content')
                
                db.session.commit()
                return NoteSchema().dump(note),200
            
        return {"error":"Note not found"},404
            
        
            
            
class DeleteNote(Resource):
    def delete(self,id):
        user_id = session.get("user_id")
        user = User.query.get(user_id)
        
        for note in user.notes:
            if note.id == id:
                db.session.delete(note)
                db.session.commit()
                return NoteSchema().dump(note),200
        return make_response(jsonify({"error":"Note not found"})),404
        
    

class SignUp(Resource):
    def post(self):
        data = request.get_json(silent=True) or {}
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        
        if not username or not email or not password:
            return {"error":"username and email and password are required"},400
        
        existing_user =  User.query.filter(
            (User.username == username) |
            (User.email == email)
        ).first()
        
        if existing_user:
            return {"error":"User already exists"},400
        
        user = User(username=username,email=email)
        user.password_hash = password
        
        db.session.add(user)
        db.session.commit()
        
        return UserSchema().dump(user),201
    
class Login(Resource):
    def post(self):
        data = request.get_json(silent=True) or {}
        username = data.get("username")
        password = data.get("password")
        
        if not username or not password:
            return {"error":"username and password are required"},400
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.authenticate(password):
            session.clear()
            session['user_id'] = user.id
            user_data = UserSchema().dump(user)
            return {"message":"Logged in successfully","User: ": user_data},200
        return {"error":"invalid username or password"},401
    
class Logout(Resource):
    def delete(self):
        session.clear()
        return jsonify({"message":"Logout successful"})
    
class Me(Resource):
    def get(self):   
        user_id = session.get("user_id")
        
        user = User.query.get(user_id)
        
        if user is None:
            return {"error":"User not found"},404
        
        return UserSchema().dump(user),200


        
api.add_resource(Home,"/",endpoint="/")
api.add_resource(Notes,"/notes")
api.add_resource(NoteByID,"/notes/<int:id>")
api.add_resource(CreateNote,"/notes")
api.add_resource(UpdateNote,"/notes/<int:id>")
api.add_resource(DeleteNote,"/notes/<int:id>")
api.add_resource(SignUp,"/signup",endpoint="signup")
api.add_resource(Login,"/login",endpoint="login")
api.add_resource(Logout,"/logout")
api.add_resource(Me,"/me")


if __name__ == "__main__":
    app.run(port=5555,debug=True)



