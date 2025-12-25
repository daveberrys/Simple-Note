import flet as ft

def s(onChange) -> None:
    return ft.TextField(
        on_change=onChange,
        value="Type notes here...",
        multiline=True,
        expand=True,
        border=ft.InputBorder.NONE
    )
