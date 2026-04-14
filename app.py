from flask import Flask
from flask_SQLAlchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///productivity.db'

db = SQLAlchemy(app)

@app.route('/')
def index():
    return 'WELCOME TO THE PRODUCTIVITY APP'


if __name__ == '__main__':
    app.run(debug=True)