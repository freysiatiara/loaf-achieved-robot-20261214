import os

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError("entry.png is missing")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > 1048576:
        raise ValueError("entry.png exceeds 1048576 bytes")
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a valid PNG")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
