from flask import Flask, render_template, request

app = Flask(_name_)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        return f"<h1>Gracias {nombre}!</h1><p>Recibimos tu correo: {correo}</p><a href='/'>Volver</a>"
    return render_template('index.html')

if _name_ == '_main_':
    app.run(host='0.0.0.0', port=10000)
