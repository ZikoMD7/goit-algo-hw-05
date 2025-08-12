def caching_fibonacci():
    cache = {}  # словник для збереження вже обчислених значень

    def fibonacci(n):
        # перевірка
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # перевірка чи значення у кеші
        if n in cache:
            return cache[n]

        # обчислюємо рекурсивно
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


# Приклад використання
fib = caching_fibonacci()

print(fib(10))  # 55
print(fib(15))  # 610
print(fib(10))  # 55, але тепер уже з кешу — швидко
