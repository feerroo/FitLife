def fit_life_info():
    """Собирает данные пользователя, проводит расчет, дает рекомендации"""
    # Присвоил переменным значения с помощью input, преобразовал типы данных
    user_name = input('Здравствуйтe! Укажите Ваше имя: ')
    user_name = user_name.strip().title()
    user_age = int(input('Укажите свой возраст: '))
    user_kg = input('Укажите свой вес (в кг): ')
    user_kg_float = float(user_kg)
    user_height = input('Укажите свой рост (в метрах, например, 1.75): ')
    user_height_float = float(user_height)

    print('Прекрасно!')    # добавил для разнообразия:)

    bmi = user_kg_float / (user_height_float ** 2)   # расчёт ИМТ
    bmi_round = round(bmi, 1)    # округление ИМТ
    water_ml = user_kg_float * 30    # формула по рекомендации воды
    water_l = water_ml / 1000

    # Окончательный вывод
    print(f'Отчет для пользователя: {user_name} ({user_age}г.) ')
    print(f'Твой Индекс Массы Тела: {bmi_round}')
    print(f'Рекомендуемая норма воды: {water_l} л. в день')
    print('Расчет окончен. Будьте здоровы!')


fit_life_info()
