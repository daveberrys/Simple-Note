def saveFile(path: str, content: str) -> None:
    with open(path, "w") as f:
        f.write(content)