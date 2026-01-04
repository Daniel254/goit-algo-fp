import random
import matplotlib.pyplot as plt


def simulate_dice_rolls(num_rolls):
    sum_counts = {i: 0 for i in range(2, 13)}
    
    # Симуляція кидків
    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        dice_sum = dice1 + dice2
        sum_counts[dice_sum] += 1
    
    # Обчислення ймовірності для кожної суми
    probabilities = {
        dice_sum: count / num_rolls 
        for dice_sum, count in sum_counts.items()
    }
    
    return probabilities


def plot_probabilities(probabilities, num_rolls):
    sums = list(probabilities.keys())
    probs = list(probabilities.values())
    
    # Створення графіка
    plt.figure(figsize=(10, 6))
    bars = plt.bar(sums, probs, tick_label=sums, color='steelblue', edgecolor='black')
    plt.xlabel('Сума чисел на кубиках')
    plt.ylabel('Ймовірність')
    plt.title(f'Ймовірність суми чисел на двох кубиках (Монте-Карло, {num_rolls} кидків)')
    
    # Додавання відсотків випадання на графік
    for i, (bar, prob) in enumerate(zip(bars, probs)):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), 
                 f"{prob*100:.2f}%", ha='center', va='bottom', fontsize=9)
    
    plt.ylim(0, max(probs) * 1.15)  # Збільшуємо верхню межу для тексту
    plt.tight_layout()
    plt.show()


def print_comparison_table(probabilities):
    # Аналітичні ймовірності для суми двох кубиків
    analytical = {
        2: 1/36,
        3: 2/36,
        4: 3/36,
        5: 4/36,
        6: 5/36,
        7: 6/36,
        8: 5/36,
        9: 4/36,
        10: 3/36,
        11: 2/36,
        12: 1/36
    }
    
    print("\n" + "=" * 70)
    print(f"{'Сума':^8} | {'Монте-Карло':^15} | {'Аналітична':^15} | {'Різниця':^15}")
    print("=" * 70)
    
    for dice_sum in range(2, 13):
        mc_prob = probabilities[dice_sum]
        an_prob = analytical[dice_sum]
        diff = abs(mc_prob - an_prob)
        
        print(f"{dice_sum:^8} | {mc_prob*100:>10.2f}%     | {an_prob*100:>10.2f}%     | {diff*100:>10.4f}%")
    
    print("=" * 70)
    
    return analytical


if __name__ == "__main__":
    # Виконуємо симуляцію з різною кількістю кидків
    for accuracy in [100, 1000, 10000, 100000]:
        print(f"\n{'#' * 70}")
        print(f"Симуляція з {accuracy} кидками")
        print(f"{'#' * 70}")
        
        # Симуляція кидків і обчислення ймовірностей
        probabilities = simulate_dice_rolls(accuracy)

        # Виведення таблиці порівняння
        print_comparison_table(probabilities)
        
        plot_probabilities(probabilities, accuracy)