import flet as ft
import mysql.connector

# Función para verificar usuario en la base de datos
def verificar_credenciales(usuario, clave):
    try:
        conexion = mysql.connector.connect(
            host="172.16.5.9",
            user="root",
            password="",  # Cambia esto por tu contraseña real
            database="restaurante"
        )
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (usuario, clave))
        resultado = cursor.fetchone()
        conexion.close()
        return resultado is not None
    except Exception as e:
        print(f"Error: {e}")
        return False

# UI con Flet
def main(page: ft.Page):

    def login_click(e):
        usuario = usuario_field.value
        clave = clave_field.value

        if verificar_credenciales(usuario, clave):
            resultado_text.value = f"✅ Bienvenido, {usuario}!"
            resultado_text.color = ft.Colors.GREEN
        else:
            resultado_text.value = "❌ Usuario o contraseña incorrecta"
            resultado_text.color = ft.Colors.RED

        page.update()

    page.title = "Login con Flet + MariaDB"
    page.window_width = 400
    page.window_height = 300

    usuario_field = ft.TextField(label="Usuario", width=300)
    clave_field = ft.TextField(label="Contraseña", password=True, can_reveal_password=True, width=300)
    boton_login = ft.ElevatedButton(text="Iniciar sesión", on_click=login_click)
    resultado_text = ft.Text("")

    page.add(
        ft.Column([
            ft.Text("Iniciar sesión", size=20, weight="bold"),
            usuario_field,
            clave_field,
            boton_login,
            resultado_text
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(target=main)
