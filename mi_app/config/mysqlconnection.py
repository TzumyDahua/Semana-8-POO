import pymysql.cursors

class MySQLConnection:
    def __init__(self, db):
        # Configuración de la conexión a tu base de datos local
        connection = pymysql.connect(host = 'localhost',
                                    user = 'root', # Cambia si tu usuario es distinto
                                    password = 'root', # Cambia por tu contraseña de MySQL
                                    db = db,
                                    charset = 'utf8mb4',
                                    cursorclass = pymysql.cursors.DictCursor,
                                    autocommit = True)
        self.connection = connection

    def query_db(self, query, data=None):
        with self.connection.cursor() as cursor:
            try:
                query = cursor.mogrify(query, data)
                print("Ejecutando Consulta:", query)
                cursor.execute(query)
                if query.lower().find("insert") >= 0:
                    self.connection.commit()
                    return cursor.lastrowid
                elif query.lower().find("select") >= 0:
                    result = cursor.fetchall()
                    return result
                else:
                    self.connection.commit()
            except Exception as e:
                print("Ocurrió un error:", e)
                return False
            finally:
                self.connection.close()

def connectToMySQL(db):
    return MySQLConnection(db)