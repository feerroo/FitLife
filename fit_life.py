def fit_life_info():
    """Собирает данные пользователя, проводит расчет, дает рекомендации"""
    # Присвоил переменным значения с помощью input, преобразовал типы данных
    user_name = input('Здравствуйтe! Укажите Ваше имя: ')
    user_name = user_name.strip().title()
    user_age = int(input('Укажите свой возраст: '))
    user_kg = float(input('Укажите свой вес (в кг): '))
    user_height = float(
        input('Укажите свой рост (в метрах, например, 1.75): '))
    print('Прекрасно!')    # добавил для разнообразия:)
    FORMULA = 30  # константа для вычисления рекомендации воды
    bmi = user_kg / (user_height ** 2)   # расчёт ИМТ
    bmi_round = round(bmi, 1)    # округление ИМТ
    water_ml = user_kg * FORMULA    # формула по рекомендации воды
    water_l = water_ml / 1000

    # Окончательный вывод
    print(f'Отчет для пользователя: {user_name} ({user_age}г.) ')
    print(f'Твой Индекс Массы Тела: {bmi_round}')
    print(f'Рекомендуемая норма воды: {water_l} л. в день')
    print('Расчет окончен. Будьте здоровы!')


fit_life_info()
