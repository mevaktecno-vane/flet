import flet as ft


class FormularioApp:
    def __init__(self):
        # Campos de texto
        self.nombre = ft.TextField(
            label="Nombre",
            width=300,
            bgcolor=ft.Colors.BLUE_50,
            border_color=ft.Colors.BLUE,
            border_radius=10
        )
        self.correo = ft.TextField(
            label="Correo",
            width=300,
            bgcolor=ft.Colors.BLUE_50,
            border_color=ft.Colors.BLUE,
            border_radius=10
        )

        # Texto de mensajes (errores / confirmaciones)
        self.resultado = ft.Text(value="", size=16, weight=ft.FontWeight.BOLD)

        # Lista donde se mostrarán los usuarios agregados
        self.lista = ft.ListView(expand=1, spacing=5)

    # Función para enviar datos
    def enviar_datos(self, e):
        if not self.nombre.value or not self.correo.value:
            self.resultado.value = "⚠️ Por favor completá todos los campos."
            self.resultado.color = ft.Colors.RED
        elif "@" not in self.correo.value:
            self.resultado.value = "⚠️ El correo no es válido."
            self.resultado.color = ft.Colors.RED
        else:
            # Mostrar en pantalla
            self.lista.controls.append(
                ft.Text(f"{self.nombre.value} - {self.correo.value}",
                        size=14, color=ft.Colors.BLACK87)
            )

            # Guardar en archivo
            with open("datos.txt", "a") as f:
                f.write(f"{self.nombre.value}, {self.correo.value}\n")

            self.resultado.value = "✅ Usuario agregado y guardado en datos.txt"
            self.resultado.color = ft.Colors.GREEN

            # Limpiar campos
            self.nombre.value = ""
            self.correo.value = ""

        self.page.update()

    # Función para limpiar formulario y mensajes
    def limpiar(self, e):
        self.nombre.value = ""
        self.correo.value = ""
        self.resultado.value = ""
        self.page.update()

    # Función principal de la app
    def main(self, page: ft.Page):
        self.page = page
        self.page.title = "Formulario de Usuarios"
        self.page.bgcolor = ft.Colors.LIGHT_BLUE_100
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.page.vertical_alignment = ft.MainAxisAlignment.START

        # Título estilizado
        titulo = ft.Text(
            "Registro de Usuarios",
            size=30,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_900
        )

        # Botones
        boton_enviar = ft.ElevatedButton(
            text="Enviar",
            bgcolor=ft.Colors.GREEN,
            color=ft.Colors.WHITE,
            on_click=self.enviar_datos,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12))
        )

        boton_limpiar = ft.OutlinedButton(
            text="Limpiar",
            on_click=self.limpiar,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12))
        )

        # Layout
        self.page.add(
            ft.Column(
                controls=[
                    titulo,
                    self.nombre,
                    self.correo,
                    ft.Row([boton_enviar, boton_limpiar],
                           alignment=ft.MainAxisAlignment.CENTER),
                    self.resultado,
                    ft.Divider(),
                    ft.Text("Usuarios registrados:", size=18,
                            weight=ft.FontWeight.BOLD),
                    self.lista
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        )


# Arrancamos la aplicación en el navegador
if __name__ == "__main__":
    app = FormularioApp()
    ft.app(target=app.main, view=ft.WEB_BROWSER)
