# Ввод констант
WATER_PER_KG = 30
ML_PER_LITER = 1000


# Заполнение данных о пользователе
print("Здравствуйте! Добро пожаловать в консольного бота FitLife!")
user_name = input("Как вас зовут? ")
try:
    user_age = int(input("Приятно познакомиться, укажите свой возраст: "))
except ValueError:
    print("Пожалуйста, укажите целое число.")
    user_age = int(input("Введите возраст еще раз: "))
print("Зафиксировали, Соберем немного данных, чтобы подготовить отчет.")


# Заполнение данных о теле пользователя
try:
    user_weight = float(input("Укажите свой вес (пример: 75.5): "))
except ValueError:
    print("Пожалуйста, укажите число (пример: 75.5).")
    user_weight = float(input("Введите свой вес еще раз: "))
try:
    user_height = float(input("Теперь укажите свой рост (пример: 1.75): "))
except ValueError:
    print("Пожалуйста, укажите число (пример: 1.75).")
    user_height = float(input("Введите свой вес еще раз: "))


# Расчет ИМТ и нормы воды в сутки
bmi = user_weight / (user_height ** 2)
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / ML_PER_LITER


# Отдача обратной связи пользователю
print(
    f"Отчёт для пользователя: {user_name} ({user_age} г.)\n"
    f"Твой Индекс Массы Тела: {bmi:.1f}\n"
    f"Рекомендуемая норма воды: {water_l:.1f} л. в день\n"
    f"Расчёт окончен. Будьте здоровы!",
)
