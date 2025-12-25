import flet as ft
from datetime import datetime
import os

def s(onSuccess=None) -> None:
    path = os.path.expanduser("~/Documents/SimpleNotesApp/")
    now = datetime.now()
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    finalFile = path + formatted + ".txt"

    with open(finalFile, "w") as file:
        file.write("")
    print("File created successfully!")
    if onSuccess:
        onSuccess()
