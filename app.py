from flask import Flask, render_template, request, redirect, url_for, flash, session
app = Flask(__name__)
# Usuarios predefinidos (simulando base de datos)
USUARIOS_REGISTRADOS = {
    'admin@correo.com': {
        'password': 'Admin123',
        'nombre': 'Administrador',
        'fecha_nacimiento': '1990-01-01'
    }
}

app.config['SECRET_KEY'] = 'CETis#61_elProfeTrevi' 

@app.route('/login')
def login():
    if session.get('logueado') ==True:
        session.clear()
        return render_template("index.html")

    return render_template("login.html")
    
    
@app.route('/validaLogin', methods=['GET', 'POST'])
def validaLogin():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        
        # Validar credenciales
        if not email or not password:
            flash('Por favor ingresa email y contraseña', 'error')
        elif email in USUARIOS_REGISTRADOS:
            usuario = USUARIOS_REGISTRADOS[email]
            if usuario['password'] == password:
                # Credenciales correctas
                session['usuario_email'] = email
                session['usuario'] = usuario['nombre']
                session['logueado'] = True

                return redirect(url_for('index'))
            else:
                flash('Contraseña incorrecta', 'error')
        else:
            flash('Usuario no encontrado', 'error')
    
    return render_template('login.html')

@app.route("/")
def index():
        # Verificar si el usuario está logueado
    #if 'usuario_email' not in session:
    #    flash('Por favor inicia sesión primero', 'error')
    #    return render_template('login.html')
       # return redirect(url_for('login'))
    
    #usuario = USUARIOS_REGISTRADOS[session['usuario_email']]
    
    
    return render_template('index.html')

@app.route("/acercas")
def acercas():
    return render_template("acercasDe.html")

@app.route("/animales")
def animales():
    return render_template("animales.html")

@app.route("/maravillas")
def maravillas():
    return render_template("7Maravillas.html")

@app.route("/vehiculos")
def vehiculos():
    return render_template("vehiculos.html")

@app.route("/registro")
def registro():
    return render_template("registro.html")

@app.route("/registrando")
def registrando():
    return ""

@app.route("/registrame", methods = ("GET", "POST"))
def registrame():
    error = None
    if request.method == "POST":
        nombreCompleto = request.form["nombreCompleto"]
        email = request.form["email"]
        password = request.form['password']
        confirmPassword = request.form['confirmPassword']
        fechaNAcimiento = request.form['fechaNacimiento']
        genero = request.form['genero']
        biografia = request.form['biografia']
        checkNotificaciones = request.form['checkNotificaciones']
        checkTerminos = request.form['checkTerminos']
        
        if password != confirmPassword:
            error = "La contraseña no coincide"
        
        if error != None:
            flash(error)
            return render_template("registro.html")
        else:
            flash(f"¡Registro exitoso para el usuario: {nombreCompleto}!")
            return render_template("index.html")
        
if __name__ == "__main__":
    app.run(debug=True)