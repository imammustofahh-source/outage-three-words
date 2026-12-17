import os

TEXT = "PRODUCTION IS DOWN (Greg's 'one-line fix' deleted the users table)"

try:
    os.makedirs('/output', exist_ok=True)
    path = '/output/entry.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(TEXT)
except OSError:
    os.makedirs('output', exist_ok=True)
    path = 'output/entry.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(TEXT)
print(path)
print(TEXT)
print(len(TEXT), 'chars')
