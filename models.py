from config import db,bcrypt
from sqlalchemy.ext.hybrid import hybrid_property

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(50),unique=True,nullable=False)
    email = db.Column(db.String(100),unique=True,nullable=False)
    notes = db.relationship("Note",back_populates="user",cascade="all,delete-orphan")
    
class Note(db.Model):
    __tablename__ = "notes"
    id = db.Column(db.Integer,primary_key=True)
    user_id = db.Column(db.Integer,db.ForeignKey("users.id",ondelete="CASCADE"),nullable = False)
    title = db.Column(db.String(50),nullable=False)
    content = db.Column(db.String(600),nullable=False)
    user = db.relationship("User",back_populates="notes")