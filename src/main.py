import flet as ft

def main(page: ft.Page):
    page.title = 'Login'
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    img_container = ft.Container(
        image=ft.DecorationImage(src=f'prova/src/assets/fundo.jpg'),
        width=454,
        height=950
    )
    texto1 = ft.Text('Login', size=20, weight=ft.FontWeight.BOLD, font_family="Roboto Slab")
    tf1 = ft.TextField(label='Email', icon=ft.Icons.EMAIL, text_size=5)
    tf2 = ft.TextField(label='Senha', 
                       icon=ft.Icons.PASSWORD,
                       password=True,
                       can_reveal_password=True)
    bt1 = ft.CupertinoButton(
        content=ft.Row(
            [
                ft.Image(src=f'prova/src/assets/ggl.png', height=35),
                ft.Text('Logar com o Google', color=ft.Colors.GREY_700)
            ]
        ),
        border_radius=20,
        bgcolor=ft.Colors.GREY_200
    )
    bt2 = ft.CupertinoButton(
        content=ft.Row(
            [
                ft.Image(src=f'prova/src/assets/ppl.png', height=35),
                ft.Text('Logar com a Apple', color=ft.Colors.GREY_700)
            ]
        ),
        border_radius=25,
        bgcolor=ft.Colors.GREY_200
    )
    bt3 = ft.CupertinoButton(
        bgcolor=ft.CupertinoColors.ACTIVE_BLUE,
        content=ft.Text(
            'Fazer Login',
            color=ft.CupertinoColors.WHITE
        ),
        border_radius=50,
    )
    texto2 = ft.Text('Crie sua conta com e-mail',
                     spans=[
                         ft.TextSpan(
                             ' aqui',
                             ft.TextStyle(size=15, color=ft.Colors.BLUE_700),
                             on_click=lambda e: print(f"Clicked span: {e.control.uid}"),
                             )
                     ])
    
    coluna = ft.Column(
        controls=[
            texto1,
            tf1,
            tf2,
            bt1,
            bt2,
            bt3,
            texto2
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )

    
    page.add(
        ft.Stack(
            [
                img_container,
                ft.Container(
                    coluna,
                    margin=2,
                    padding=40,
                    bottom=80,
                    bgcolor=ft.Colors.WHITE,
                    width=450,
                    height=570,
                    border_radius=20,
                    alignment=ft.alignment.center,
                )
            ]
        ))
    
ft.app(main)