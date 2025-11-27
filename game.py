# Простые крестики-нолики
# Создаем папку для статистики
import os
if not os.path.exists('stats'):
    os.makedirs('stats')

# Создаем пустое поле 3x3
pole = [
    [' ', ' ', ' '],
    [' ', ' ', ' '], 
    [' ', ' ', ' ']
]

# Показываем поле
def pokazat_pole():
    print("\n  0   1   2")
    for i in range(3):
        print(f"{i} {pole[i][0]} | {pole[i][1]} | {pole[i][2]}")
        if i < 2:
            print("  ---------")

# Проверяем победу
def proverit_pobedu(igrok):
    # Проверяем строки
    for i in range(3):
        if pole[i][0] == pole[i][1] == pole[i][2] == igrok:
            return True
    
    # Проверяем столбцы
    for i in range(3):
        if pole[0][i] == pole[1][i] == pole[2][i] == igrok:
            return True
    
    # Проверяем диагонали
    if pole[0][0] == pole[1][1] == pole[2][2] == igrok:
        return True
    if pole[0][2] == pole[1][1] == pole[2][0] == igrok:
        return True
    
    return False

# Проверяем ничью
def proverit_nichyu():
    for i in range(3):
        for j in range(3):
            if pole[i][j] == ' ':
                return False
    return True

# Главная программа
print("=== КРЕСТИКИ-НОЛИКИ ===")
print("Правила: вводите два числа через пробел (ряд столбец)")
print("Например: 0 1 - это первый ряд, второй столбец")

# Выбираем кто ходит первым случайно
import random
igrok = random.choice(['X', 'O'])
print(f"Первым ходит: {igrok}")

igraem = True
while igraem:
    pokazat_pole()
    
    # Ход игрока
    while True:
        try:
            hod = input(f"Игрок {igrok}, ваш ход: ").split()
            if len(hod) != 2:
                print("Нужно два числа! Например: 1 2")
                continue
            
            row = int(hod[0])
            col = int(hod[1])
            
            if row < 0 or row > 2 or col < 0 or col > 2:
                print("Числа должны быть от 0 до 2!")
                continue
                
            if pole[row][col] != ' ':
                print("Эта клетка уже занята!")
                continue
                
            break
        except:
            print("Ошибка! Вводите числа от 0 до 2")
    
    # Ставим крестик или нолик
    pole[row][col] = igrok
    
    # Проверяем победу
    if proverit_pobedu(igrok):
        pokazat_pole()
        print(f"*** Игрок {igrok} победил! ***")
        
        # Сохраняем результат
        with open('stats/game_stats.txt', 'a') as f:
            f.write(f"Победитель: {igrok}\n")
        
        break
    
    # Проверяем ничью
    if proverit_nichyu():
        pokazat_pole()
        print("*** Ничья! ***")
        
        # Сохраняем результат
        with open('stats/game_stats.txt', 'a') as f:
            f.write("Ничья\n")
        
        break
    
    # Меняем игрока
    if igrok == 'X':
        igrok = 'O'
    else:
        igrok = 'X'

# Спрашиваем про новую игру
while True:
    otvet = input("\nХотите сыграть еще раз? (да/нет): ").lower()
    if otvet in ['да', 'д', 'yes', 'y']:
        # Создаем новое поле
        pole = [
            [' ', ' ', ' '],
            [' ', ' ', ' '], 
            [' ', ' ', ' ']
        ]
        
        # Выбираем нового первого игрока
        igrok = random.choice(['X', 'O'])
        print(f"\nНовая игра! Первым ходит: {igrok}")
        
        # Начинаем заново
        igraem = True
        break
    elif otvet in ['нет', 'н', 'no', 'n']:
        print("Спасибо за игру!")
        break
    else:
        print("Пожалуйста, введите 'да' или 'нет'")