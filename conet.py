import mysql.connector
from mysql.connector import Error

def verificar_conexion():
    try:
        conexion = mysql.connector.connect(
            host='172.16.5.9',
            user='root',
            password='',
            database='restaurante'
        )
        if conexion.is_connected():
            print("conexion exitosa a la base de datos")
            return True
        else: 
            print("no se pudo conectar")
            return False
    except Error as e:
        print(f"error al conectarse a la base d atos: {e}")
        return False

