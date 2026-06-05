import os

size = os.path.getsize('js/gameEngine.js')
with open('js/gameEngine.js', 'rb') as f:
    if size > 1000:
        f.seek(size - 1000)
    data = f.read()

print(data.decode('utf-8', errors='replace'))
