# Интернет-магазин ShopStore

Полнофункциональное веб-приложение интернет-магазина на Django с PostgreSQL.

## Функционал

### Для покупателей:
- ✅ Просмотр каталога товаров с фильтрацией (по категории, цене)
- ✅ Сортировка товаров (по цене, названию, дате)
- ✅ Поиск товаров
- ✅ Детальная страница товара
- ✅ Корзина покупок (добавление/удаление/изменение количества)
- ✅ Оформление заказа с данными доставки и выбором способа оплаты
- ✅ Регистрация и авторизация
- ✅ Личный кабинет с историей заказов

### Для администратора:
- ✅ Django Admin для управления всеми сущностями
- ✅ Управление товарами, категориями, изображениями
- ✅ Управление заказами и статусами
- ✅ Управление пользователями

## Технологии

- **Backend:** Django 5.2, Django REST Framework
- **Frontend:** Django Templates, Bootstrap 5, JavaScript
- **База данных:** PostgreSQL (SQLite для разработки)
- **Дополнительно:** Pillow (изображения), django-crispy-forms, django-filter

## Структура проекта

```
shop_project/
├── accounts/          # Приложение для управления пользователями
├── shop/              # Приложение каталога товаров
├── cart/              # Приложение корзины покупок
├── orders/            # Приложение заказов
├── shop_project/      # Настройки проекта
├── templates/         # Шаблоны
├── static/            # Статические файлы
└── media/             # Медиа файлы (изображения)
```

## Установка и запуск

### Требования
- Python 3.8+
- pip

### Шаги установки

1. **Клонирование репозитория**
```bash
git clone <repository-url>
cd shop_project
```

2. **Создание виртуального окружения**
```bash
python -m venv venv
```

3. **Активация виртуального окружения**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate

```
4. **Установка зависимостей**
```bash
pip install -r requirements.txt

5. **Настройка базы данных**

Для разработки используется SQLite (по умолчанию).

Для PostgreSQL измените настройки в `shop_project/settings.py`:
```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "shop_db",
        "USER": "postgres",
        "PASSWORD": "your_password",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

6. **Применение миграций**
```bash
python manage.py migrate
```

7. **Создание суперпользователя**
```bash
python manage.py createsuperuser
```

Или используйте готовый скрипт:
```bash
python create_superuser.py
```
- email= `admin@shopstore.ru `
- Логин: `admin`
- Пароль: `admin12345`

8. **Заполнение тестовыми данными**
```bash
python populate_data.py
```

9. **Запуск сервера**
```bash
python manage.py runserver
```

10. **Открытие приложения**

Перейдите в браузере по адресу:
- Главная страница: http://127.0.0.1:8000/
- Админ-панель: http://127.0.0.1:8000/admin/

## Использование

### Для покупателей

1. **Регистрация:** http://127.0.0.1:8000/accounts/register/
2. **Вход:** http://127.0.0.1:8000/accounts/login/
3. **Каталог товаров:** http://127.0.0.1:8000/
4. **Корзина:** http://127.0.0.1:8000/cart/
5. **Личный кабинет:** http://127.0.0.1:8000/accounts/profile/

### Для администратора

1. **Вход в админку:** http://127.0.0.1:8000/admin/
2. **Управление товарами:** Добавление, редактирование, удаление товаров
3. **Управление категориями:** Создание категорий для товаров
4. **Управление заказами:** Просмотр, изменение статусов заказов
5. **Управление пользователями:** Просмотр и редактирование пользователей

## Модели данных

### accounts.User
Расширенная модель пользователя с полями:
- email, phone, avatar
- address, city, postal_code
- date_of_birth

### shop.Category
Категории товаров:
- name, slug, description, image

### shop.Product
Товары:
- name, slug, description
- price, old_price, stock, available
- category (ForeignKey)

### shop.ProductImage
Изображения товаров:
- product (ForeignKey), image, alt_text, is_main

### cart.Cart
Корзина покупок:
- user (OneToOne), session_key
- items (RelatedManager)

### cart.CartItem
Элементы корзины:
- cart (ForeignKey), product (ForeignKey)
- quantity

### orders.Order
Заказы:
- order_number, user, status
- total_price
- Данные доставки: first_name, last_name, email, phone, address, city, postal_code

### orders.OrderItem
Элементы заказа:
- order (ForeignKey), product (ForeignKey)
- product_name, price, quantity

### orders.Payment
Оплата заказа:
- order (OneToOne)
- payment_method, status, amount
- transaction_id

## Статусы заказа

- `pending` - В ожидании
- `confirmed` - Подтвержден
- `processing` - В обработке
- `shipped` - Отправлен
- `delivered` - Доставлен
- `cancelled` - Отменен

## Способы оплаты

- `cash` - Наличными при получении
- `card` - Картой при получении
- `online` - Онлайн оплата

## Дополнительные возможности

### Фильтрация товаров
- По категории
- По цене (от/до)
- Сортировка по цене, названию, дате

### Поиск
- Поиск по названию и описанию товара

### Корзина
- Добавление товаров
- Изменение количества
- Удаление товаров
- Очистка корзины

### Оформление заказа
- Ввод данных доставки
- Выбор способа оплаты
- Подтверждение заказа

## Разработка

### Создание миграций
python manage.py makemigrations

### Применение миграций
python manage.py migrate

### Создание суперпользователя
python manage.py createsuperuser

### Сбор статических файлов
python manage.py collectstatic

## Запуск проекта
python manage.py runserver
