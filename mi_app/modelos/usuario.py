from mi_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

# Definimos una expresión regular para validar el formato del email
EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')

class Usuario:
    def __init__(self, data):
        # Abstracción: Solo mapeamos lo que necesitamos de la base de datos
        self.id = data.get('id')
        self.nombre = data.get('nombre')
        self.apellido = data.get('apellido')
        self.email = data.get('email')
        self.password = data.get('password')
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')

    @staticmethod
    def validar_registro(formulario):
        """
        Método estático para centralizar la lógica de validación.
        """
        es_valido = True
        
        # Validación de longitud (mínimo 2 caracteres para nombres)
        if len(formulario['nombre']) < 2:
            flash("El nombre debe tener al menos 2 caracteres.", "registro")
            es_valido = False
            
        if len(formulario['apellido']) < 2:
            flash("El apellido debe tener al menos 2 caracteres.", "registro")
            es_valido = False

        # Validación de formato de Email
        if not EMAIL_REGEX.match(formulario['email']):
            flash("La dirección de correo electrónico no es válida.", "registro")
            es_valido = False
            
        # Validación de contraseña (ejemplo: seguridad mínima)
        if len(formulario['password']) < 8:
            flash("La contraseña debe tener al menos 8 caracteres.", "registro")
            es_valido = False
            
        return es_valido

    @classmethod
    def guardar(cls, data):
        """
        Método de clase para insertar un nuevo usuario.
        """
        query = """
                INSERT INTO usuarios (nombre, apellido, email, password, created_at, updated_at)
                VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s, NOW(), NOW());
                """
        # Asegúrate de cambiar 'mi_esquema' por el nombre real de tu base de datos
        return connectToMySQL('mi_esquema').query_db(query, data)