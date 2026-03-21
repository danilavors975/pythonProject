
def get_mask_card_number(card_number: str) -> str:
    """Функция для маскировки номера карты """

    card_str = str(card_number)

    if len(card_str) != 16:
        raise ValueError("Номер карты должен содержать 16 цифр.")

    formatted_number_card = f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"
    return formatted_number_card




def get_mask_account(account_number: str) -> str:
    """Функция для маскировки банковского счета"""

    clean_number = "".join(filter(str.isdigit, account_number))

    # Проверяем, что номер содержит минимум 4 цифры
    if len(clean_number) < 4:
        raise ValueError(f"Номер счета должен содержать минимум 4 цифры. Получено: {len(clean_number)} цифр")

    # Возвращаем последние 4 цифры с маскировкой
    return f"**{clean_number[-4:]}"

