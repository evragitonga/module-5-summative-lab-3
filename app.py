from flask import Flask
from flask_migrate import Migrate
from config import db,bcrypt
from models import User,Note

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///user.db"
app.config["SQLALCHEMY_ECHO"] = True

db.init_app(app)
bcrypt.init_app(app)

migrate = Migrate(app,db)

