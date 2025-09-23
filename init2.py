import flet as ft
from fpdf import FPDF  # <-- importamos fpdf
import os


class RatingStars:
    def __init__(self, max_stars=5):
        self.max_stars = max_stars
        self.rating = 0
        self.stars = []

    def build(self):
        self.stars = [
            ft.IconButton(
                icon=ft.Icons.STAR_BORDER,
                icon_color="amber",
                selected_icon=ft.Icons.STAR,
                selected=False,
                on_click=lambda e, i=i: self.set_rating(i + 1),
            )
            for i in range(self.max_stars)
        ]
        return ft.Row(self.stars, spacing=5)

    def set_rating(self, value):
        self.rating = value
        for i, star in enumerate(self.stars):
            star.selected = i < value
        for star in self.stars:
            star.update()


class FormularioApp:
    def __init__(self):
        self.nombre = ft.TextField(label="Nombre", width=300, color="black")
        self.correo = ft.TextField(label="Correo", width=300, color="black")
        self.edad = ft.TextField(label="Edad", width=300, color="black")
        self.telefono = ft.TextField(
            label="Teléfono", width=300, color="black")
        self.comentarios = ft.TextField(
            label="Comentarios", width=300, multiline=True, color="black")
        self.rating = RatingStars()
        self.resultado = ft.Text(value="", size=14, color="black")

    def enviar_datos(self, e):
        self.resultado.value = (
            f"Nombre: {self.nombre.value}\n"
            f"Correo: {self.correo.value}\n"
            f"Edad: {self.edad.value}\n"
            f"Teléfono: {self.telefono.value}\n"
            f"Comentarios: {self.comentarios.value}\n"
            f"Calificación: {self.rating.rating} estrellas"
        )
        self.resultado.color = "green"
        self.resultado.update()
        self.page.update()

    def limpiar(self, e):
        self.nombre.value = ""
        self.correo.value = ""
        self.edad.value = ""
        self.telefono.value = ""
        self.comentarios.value = ""
        self.rating.set_rating(0)
        self.resultado.value = ""
        self.page.update()

    def generar_pdf(self, e):
        # Crear el PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        pdf.cell(200, 10, txt="Datos del Formulario", ln=True, align="C")
        pdf.ln(10)  # salto de línea

        pdf.cell(200, 10, txt=f"Nombre: {self.nombre.value}", ln=True)
        pdf.cell(200, 10, txt=f"Correo: {self.correo.value}", ln=True)
        pdf.cell(200, 10, txt=f"Edad: {self.edad.value}", ln=True)
        pdf.cell(200, 10, txt=f"Teléfono: {self.telefono.value}", ln=True)
        pdf.multi_cell(0, 10, txt=f"Comentarios: {self.comentarios.value}")
        pdf.cell(
            200, 10, txt=f"Calificación: {self.rating.rating} estrellas", ln=True)

        # Guardar el PDF en el mismo directorio
        filename = "formulario.pdf"
        pdf.output(filename)

        self.resultado.value = f"✅ PDF generado: {os.path.abspath(filename)}"
        self.resultado.color = "blue"
        self.resultado.update()
        self.page.update()

    def main(self, page: ft.Page):
        self.page = page
        page.title = "Formulario Flet"
        page.bgcolor = "#E3F2FD"
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.scroll = "auto"

        boton_enviar = ft.ElevatedButton(
            text="Enviar", on_click=self.enviar_datos)
        boton_limpiar = ft.OutlinedButton(
            text="Limpiar", on_click=self.limpiar)
        boton_pdf = ft.ElevatedButton(
            text="Exportar a PDF", on_click=self.generar_pdf)

        formulario_card = ft.Container(
            content=ft.Column(
                [
                    ft.Text("Registro de Usuarios", size=24,
                            weight=ft.FontWeight.BOLD, color="black"),
                    self.nombre,
                    self.correo,
                    self.edad,
                    self.telefono,
                    self.comentarios,
                    ft.Text("Calificación:", size=16,
                            weight=ft.FontWeight.BOLD, color="black"),
                    self.rating.build(),
                    ft.Row([boton_enviar, boton_limpiar, boton_pdf],
                           alignment=ft.MainAxisAlignment.CENTER, spacing=20),
                    ft.Divider(),
                    self.resultado,
                ],
                tight=True,
                spacing=15,
            ),
            padding=20,
            border_radius=15,
            bgcolor="white",
            shadow=ft.BoxShadow(
                blur_radius=10, color=ft.Colors.GREY_400, offset=ft.Offset(0, 2)),
            width=400,
        )

        page.add(formulario_card)


# Arrancamos la aplicación en el navegador
if __name__ == "__main__":
    app = FormularioApp()
    ft.app(target=app.main, view=ft.AppView.WEB_BROWSER)
