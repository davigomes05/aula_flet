import flet as ft

def main(page: ft.Page):
    def clicar(e):
        texto.value = "App Flet"
        page.update()
    
    texto = ft.Text("Usando o Flet")
    botão = ft.ElevatedButton(
        "Clique aqui",
        on_click=clicar
    )

    page.add(texto, botão)

ft.app(target=main)


