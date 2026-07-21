import os
from src.run import run

while True:
    text = input('jasic> ').strip()

    if not text:
        continue

    if text.lower() in ('clear', 'cls'):
        os.system('cls' if os.name == 'nt' else 'clear')
        continue

    result, error = run('<stdin>', text)

    if error:
        print(error.as_string())
    else:
        print(result)