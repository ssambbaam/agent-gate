import sys

name = (sys.argv[1].strip() if len(sys.argv) > 1 else "") or "world"
print(f"Hello, {name}!")
