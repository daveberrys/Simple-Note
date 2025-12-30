import os

import flet as ft

import src.front.ui.components.popups.new as newMenu


def s(onFileClick=None) -> None:
    path = os.path.expanduser("~/Documents/SimpleNotesApp")
    os.makedirs(path, exist_ok=True)

    fileRow = ft.Row(controls=[])

    def getFilesButtons():
        files = os.listdir(path)
        btns = []
        for filename in files:
            btns.append(
                ft.TextButton(
                    content=ft.Text(filename),
                    on_click=lambda e, f=filename: onFileClick(f),
                )
            )

        btns.append(
            ft.IconButton(
                icon=ft.Icons.ADD, on_click=lambda _: newMenu.s(onSuccess=refreshFiles)
            )
        )

        return btns

    def refreshFiles():
        fileRow.controls = getFilesButtons()
        fileRow.update()

    fileRow = ft.Row(controls=getFilesButtons(), scroll=ft.ScrollMode.ALWAYS)
    return fileRow
