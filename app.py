import os
import uuid

from flask import Flask
render_template, request, redirect,
url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename

app = Flask(__name__)

#Configuracion de la carpeta de archivos 
UPLOADS_FOLDER = 'static/uploads' app.config['UPLOAD_FOLDER'] = UPLOADS_FOLDER
os.path.join(app.root_path, 'uploads')
os.makedirs(UPLOAD_FOLDER,
exist_ok=True)

app.config 'UPLOAD_FOLDER'=
UPLOADS_FOLDER
app.config'SQLALCHEMY_DATABASE_URI'=
'sqlite:///archivos.db'
app.config'SQLALCHEMY_TRACK_MODIFICANTIONS'=False

#Conexion con SQLAlchemy
db = SQLAlchemy(app)


#Modelo de archivos 
class Archivo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)

#Pagina principal
@app.router('/')
def index():
    archivos = Archivos query.all() return
render_template('Demostrativa.HTML', archivos=archivos)

#Ruta para subir archivos 
@app.router('/subir', methods='POST')
def subir_archivo():

    #Verificar si existe el archivo 
    if 'archivo' not in request.files:
        return 'No se encontro el campo de archivos', 400

        file = request.files'archivo'

        #Verificar si se selecciono un archivo
        if file.filename =
           return 'No seleccionaste ningun archivo', 400
           #Limpiar el nombre del archivo
           filename =
secure_filename(file.filename)

        if not filename:
            return 'Nombre de archivo no valido', 400

            #Crear un nombre unico para evitar sobrescribir archivos
            nombre_guardado = str(uuid.uuid4())
            + '_' + filename

            #Guarda informacion en  SQLAlchemy
            nuevo_archivo = Archivo(
                nombre=filename,
                ruta=nombre_guardado
            )

            db.sesion.add(nuevo_archivo)
            db.sesion.commit()

            return redirect(url_for('index'))

#Ejecutar aplicacion
if __name__=='__main__':

    with app.app_contex():
        db.create_all()

    app.run(debug=True)
from flask import Flask, request, redirect, url_for, render_template
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Carpeta donde se guardarán los archivos subidos
UPLOADS_FOLDER = 'uploads'
os.makedirs(UPLOADS_FOLDER, exist_ok=True)
app.config['UPLOADS_FOLDER'] = UPLOADS_FOLDER

@app.route('/')
def index():
    return render_template('Demostrativa.HTML')

@app.route('/subir', methods=['POST'])
def subir_archivo():
    # Verificar si el archivo viene en la petición
    if 'archivo' not in request.files:
        return 'No se encontró el campo del archivo', 400
    
    file = request.files['archivo']
    
    # Si el usuario no selecciona un archivo
    if file.filename == '':
        return 'No seleccionaste ningún archivo', 400
    
    if file:
        # Limpiar el nombre del archivo por seguridad
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        return f'¡Archivo subido con éxito como: {filename}!'

if __name__ == '__main__':
    app.run(debug=True)
