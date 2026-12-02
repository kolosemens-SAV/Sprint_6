from datetime import datetime, timedelta

# Наборы данных для заказа

def future_date(days=3):
    """Дата в будущем в формате ДД.ММ.ГГГГ — чтобы тесты не ломались со временем."""
    return (datetime.now() + timedelta(days=days)).strftime("%d.%m.%Y")


ORDER_DATA = [
    {
        "name": "Иван",
        "surname": "Петров",
        "address": "Москва, ул. Ленина, 1",
        "metro": "Черкизовская",
        "phone": "+79991112233",
        "date": future_date(3),
        "rental_period": "сутки",
        "color": "black",
        "comment": "Позвонить за час"
    },
    {
        "name": "Анна",
        "surname": "Сидорова",
        "address": "Москва, пр. Мира, 10",
        "metro": "Сокольники",
        "phone": "+79994445566",
        "date": future_date(5),
        "rental_period": "двое суток",
        "color": "grey",
        "comment": ""
    }
]