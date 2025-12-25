def readFile(path: str) -> str:
    with open(path, "r") as f:
        return f.read()