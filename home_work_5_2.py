import re

def generator_numbers(text: str):
    # Знаходимо всі числа (і цілі, і з плаваючою крапкою)
    for match in re.findall(r"\d+(?:\.\d+)?", text):
        yield float(match)  # перетворюємо в float і повертаємо через yield

def sum_profit(text,func):
    result=0
    gen=func(text)
    while True:
        try:
            result=result+next(gen)
        except StopIteration:
            break
    return result


# Приклад використання
text = "Дохід: 1000.01, бонус: 27.45, премія: 324 і ще 500 "

total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
