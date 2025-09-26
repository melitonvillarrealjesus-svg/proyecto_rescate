import flet as ft


def main(page: ft.Page):
    def enviar_alerta(e):
        page.add(ft.Text("🚨 Alerta enviada!",color="red", size=20))

    page.add(ft.Text("🆘 el sistema rescate escolar", size= 30),
                ft.ElevatedButton("Enviar alerta", on_click=enviar_alerta))

ft.app(target=main)
