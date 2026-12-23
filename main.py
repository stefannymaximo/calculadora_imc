import flet as ft

def main(page: ft.Page):

    #Tema claro, para os campos ficarem legíveis também no modo escuro
    page.theme_mode = ft.ThemeMode.LIGHT

    #Mostra o alerta
    def mostrar_aviso(texto):
        page.banner.content = ft.Text(texto)
        page.banner.open = True
        page.update()

    #Fecha o alerta
    def close_banner(e):
        page.banner.open = False
        page.update()

    #Formatar a altura
    def formatar_altura(e):
        texto = altura.value.replace(",", "").replace(".", "").strip()
        if texto.isdigit() and len(texto) >= 3:
            altura.value = f"{texto[:-2]}.{texto[-2:]}" 
        page.update()

    #Classificação e imagem
    def classificar_imc(imc, genero):
        if genero == "Feminino":
            if imc < 18.5:
                return "Abaixo do peso", "mulher_amarela.png"
            elif imc < 25:
                return "Peso ideal", "mulher_verde.png"
            elif imc < 30:
                return "Sobrepeso", "mulher_laranja.png"
            elif imc < 35:
                return "Obesidade grau 1", "mulher_vermelha.png"
            else:
                return "Obesidade grau 2 ou mais", "mulher_vermelha.png"
        else:
            if imc < 18.5:
                return "Abaixo do peso", "homem_amarelo.png"
            elif imc < 25:
                return "Peso ideal", "homem_verde.png"
            elif imc < 30:
                return "Sobrepeso", "homem_laranja.png"
            elif imc < 35:
                return "Obesidade grau 1", "homem_vermelho.png"
            else:
                return "Obesidade grau 2 ou mais", "homem_vermelho.png"

    #Calcular IMC
    def calcular(e):
        if not peso.value or not altura.value or not genero.value:
            mostrar_aviso("Ops, preencha todos os campos")
            return

        try:
            valor_peso = float(peso.value.replace(",", "."))
            valor_altura = float(altura.value.replace(",", "."))
        except ValueError:
            mostrar_aviso("Digite valores válidos (ex: 60 e 1.65)")
            return

        #Evita divisão por zero e valores negativos
        if not (valor_peso > 0 and valor_altura > 0):
            mostrar_aviso("Peso e altura precisam ser maiores que zero")
            return

        imc = round(valor_peso / (valor_altura ** 2), 2)
        IMC.value = f"Seu IMC é {imc}"

        #Define mensagem e imagem
        mensagem, imagem = classificar_imc(imc, genero.value)
        detalhes.value = mensagem
        img_resultado.src = imagem

        page.update()

    #AppBar
    page.appbar = ft.AppBar(
        leading=ft.Icon(ft.Icons.MULTILINE_CHART),
        leading_width=40,
        title=ft.Text("Calculadora IMC"),
        center_title=False,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST
    )

    #Banner de alerta
    page.banner = ft.Banner(
        bgcolor=ft.Colors.AMBER_100,
        leading=ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, color=ft.Colors.AMBER, size=40),
        content=ft.Text("Ops, preencha todos os campos"),
        actions=[ft.TextButton("OK", on_click=close_banner)],
    )

    altura = ft.TextField(
        label="Altura (ex: 1.65)",
        hint_text="Insira sua altura",
        on_change=formatar_altura,
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    peso = ft.TextField(
        label="Peso (ex: 65)",
        hint_text="Insira seu peso",
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    genero = ft.Dropdown(
        label="Gênero",
        hint_text="Escolha o seu gênero",
        options=[
            ft.dropdown.Option("Feminino"),
            ft.dropdown.Option("Masculino"),
        ],
    )

    b_calcular = ft.ElevatedButton(text="Calcular IMC", on_click=calcular)

    IMC = ft.Text("Seu IMC é...", size=30)
    detalhes = ft.Text("Insira seus dados", size=20)
    img_resultado = ft.Image(src="logo.png", width=100, height=100, fit=ft.ImageFit.CONTAIN)

    resultado = ft.Row(
        controls=[ft.Column([IMC, detalhes]), img_resultado],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    #Layout responsivo
    layout = ft.ResponsiveRow([
        ft.Container(resultado, col={"sm": 12, "md": 12}),
        ft.Container(altura, padding=5, bgcolor=ft.Colors.WHITE, col={"sm": 12, "md": 6}),
        ft.Container(peso, padding=5, bgcolor=ft.Colors.WHITE, col={"sm": 12, "md": 6}),
        ft.Container(genero, padding=5, bgcolor=ft.Colors.WHITE, col={"sm": 12, "md": 6}),
        ft.Container(b_calcular, padding=5, bgcolor=ft.Colors.WHITE, col={"sm": 12, "md": 6}),
    ])

    page.add(page.banner)
    page.add(layout)

ft.app(target=main, assets_dir=".")
