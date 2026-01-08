def count_glass(fname):
    glass = set('eyuioa')
    count = 0
    with open(fname, 'r', encoding='utf-8') as file:
        text = file.read()
    for char in text:
        if char.lower() in glass:
            count += 1
    print(f'В файле {fname}: {count} гласных букв')


if __name__ == '__main__':
    count_glass('text.txt')