import os
from flask import Flask, render_templante
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite://archivos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

db = SQLAlchemy(app)

class Archivo(db.Model):
    id = db.Colum(db.Integer, primary_key=true)
    nombre = db.colum(db.String(200), nullabe=False)

whit app.app_context():
    db.create_all()

@app.route('/')
def index():
    archivos = Archivo.query.all()
    return render_template('index.html', archivos=archivos)

if__name__== '__main__':
   app.run(host='0.0.0.0', port=10000)
