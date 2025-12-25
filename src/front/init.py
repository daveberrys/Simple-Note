import flet as ft
import src.front.ui.components.textarea as textarea
import src.front.ui.components.topbar as topbar
import src.back.openingFiles as openingFiles
import src.back.autoSaving as autoSaving
import os

def s(page: ft.Page) -> None:
    page.title = 'Simpler Note'
    
    currentFile = None
    
    def saveWork(e):
        if currentFile:
            autoSaving.saveFile(currentFile, e.control.value)
            print(f"Auto-saved to {currentFile}")
    
    textPart = textarea.s(onChange=saveWork)
    
    def openAndDisplay(filename):
        nonlocal currentFile
        
        path = os.path.expanduser(os.path.join("~/Documents/SimpleNotesApp", filename))
        currentFile = path
        
        content = openingFiles.readFile(path)
        textPart.value = content
        textPart.update()
        
    topPart = topbar.s(onFileClick=openAndDisplay)
    
    page.add(
        ft.Column(
            [
                topPart,
                textPart
            ],
            expand=True
        )
    )