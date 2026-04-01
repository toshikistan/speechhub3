# SpeechHub3 (Django + SQLite)

MVP-проєкт для блогу та маркетплейсу логопедичних матеріалів.

## Реалізовано
- Українська локалізація інтерфейсу, timezone Kyiv.
- Акаунти: реєстрація/вхід + профіль з роллю та верифікацією продавця.
- Блог: категорії, теги, SEO-поля, rich text, обкладинка, коментарі.
- Маркетплейс: категорії, статуси модерації (`draft/pending/approved/rejected`), файли/галерея, відгуки.
- Замовлення: кошик, позиції замовлення, payment-сутність (manual/Stripe/ЮKassa-заготовка), UAH.
- Кабінет користувача: мої товари та покупки.
- Покращена адмінка з брендингом, фільтрами, пошуком.
- Сучасний frontend: sticky navbar, light/dark theme, легкі анімації й частинки.

## Швидкий старт
```bash
python -m venv .venv
source .venv/bin/activate
pip install django pillow
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Основні URL
- `/` — головна
- `/blog/` — блог
- `/market/` — маркетплейс
- `/cart/` — кошик
- `/cabinet/` — особистий кабінет
- `/admin/` — адмінка
