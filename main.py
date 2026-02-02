from flask import Flask, render_template, request, redirect, session
# Importamos usando la ruta completa desde la raíz
from mi_app.modelos.usuario import Usuario
from mi_app.servicios.notificacion_service import NotificacionService

app = Flask(__name__)
app.secret_key = "llave_secreta_para_sesiones"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/registrar', methods=['POST'])
def registrar():
    # 1. Validamos los datos usando el Modelo (POO - Encapsulamiento)
    if not Usuario.validar_registro(request.form):
        return redirect('/')

    # 2. Si es válido, lo guardaríamos en la DB (Abstracción)
    # Aquí simulamos el éxito del registro
    Usuario.guardar(request.form)
    
    # 3. Usamos el Servicio para notificar (Separación de responsabilidades)
    NotificacionService.enviar_alerta_bienvenida(request.form['nombre'])
    
    return redirect('/exito')

@app.route('/exito')
def exito():
    return "¡Registro exitoso y notificación enviada!"

if __name__ == "__main__":
    app.run(debug=True)
    