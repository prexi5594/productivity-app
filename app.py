from flask import Flask
from extensions import db, bcrypt, migrate, jwt

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = "super-secret-key"

# init extensions
db.init_app(app)
bcrypt.init_app(app)
migrate.init_app(app, db)
jwt.init_app(app)

@app.route("/")
def index():
    return "WELCOME TO THE PRODUCTIVITY APP"

# import models AFTER init
from models.user import User
from models.note import Note

# routes
from routes.auth import auth_bp
from routes.notes import notes_bp

app.register_blueprint(auth_bp)
app.register_blueprint(notes_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5000)