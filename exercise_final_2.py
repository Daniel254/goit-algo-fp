import matplotlib.pyplot as plt
import numpy as np


def draw_branch(ax, x, y, angle, length, depth):
    """
    Рекурсивна функція для малювання дерева Піфагора.
    
    Параметри:
    ax - об'єкт axes для малювання
    x, y - координати початку гілки
    angle - кут нахилу гілки (в радіанах)
    length - довжина гілки
    depth - глибина рекурсії
    """
    if depth == 0:
        return
    
    # Обчислюємо кінцеву точку гілки
    x_end = x + length * np.cos(angle)
    y_end = y + length * np.sin(angle)
    
    # Малюємо гілку
    ax.plot([x, x_end], [y, y_end], color='brown', linewidth=max(1, depth * 0.5))
    
    # Зменшуємо довжину для наступних гілок
    new_length = length * 0.7
    
    # Кут розгалуження (45 градусів = pi/4)
    branch_angle = np.pi / 4
    
    # Рекурсивно малюємо ліву та праву гілки
    draw_branch(ax, x_end, y_end, angle + branch_angle, new_length, depth - 1)
    draw_branch(ax, x_end, y_end, angle - branch_angle, new_length, depth - 1)


def draw_pythagoras_tree(depth):
    """
    Функція для візуалізації дерева Піфагора.
    
    Параметри:
    depth - рівень рекурсії (глибина дерева)
    """
    # Налаштування вікна для малювання
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f"Дерево Піфагора (глибина рекурсії: {depth})")
    
    # Початкові параметри: початок знизу по центру, гілка вгору
    start_x = 0
    start_y = 0
    start_angle = np.pi / 2  # 90 градусів - вгору
    start_length = 1
    
    # Малюємо дерево
    draw_branch(ax, start_x, start_y, start_angle, start_length, depth)
    
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # Запит у користувача рівня рекурсії
    while True:
        try:
            depth = int(input("Введіть рівень рекурсії (рекомендовано 1-15): "))
            if depth < 0:
                print("Рівень рекурсії має бути невід'ємним числом!")
                continue
            if depth > 20:
                print("Увага: занадто велика глибина може сповільнити виконання!")
            break
        except ValueError:
            print("Будь ласка, введіть ціле число!")
    
    draw_pythagoras_tree(depth)
