# Product Catalog API

Backend API для интерактивного каталога товаров с использованием Django REST Framework и PostgreSQL.

## Возможности

- ✅ Получение списка товаров с фильтрацией, поиском и сортировкой
- ✅ Детальный просмотр товара
- ✅ Управление корзиной (добавление, обновление, удаление)
- ✅ JWT аутентификация и регистрация пользователей
- ✅ Пагинация результатов
- ✅ Автоматическая документация API (Swagger/ReDoc)
- ✅ CORS поддержка для frontend
- ✅ Docker контейнеризация

## Технологический стек

- **Backend**: Django 5.0, Django REST Framework 3.14
- **Database**: PostgreSQL 15
- **Authentication**: JWT (djangorestframework-simplejwt)
- **API Documentation**: drf-spectacular (OpenAPI 3.0)
- **Filters**: django-filter
- **CORS**: django-cors-headers
- **Server**: Gunicorn
- **Containerization**: Docker, Docker Compose

## Быстрый старт

### Требования

- Docker и Docker Compose
- Python 3.11+ (для локальной разработки)

### Запуск с Docker

1. Клонируйте репозиторий:
```bash
cd /Users/tab1k/Documents/product-catalog-api
```

2. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

3. Запустите контейнеры:
```bash
docker-compose up -d
```

4. Создайте суперпользователя:
```bash
docker-compose exec web python manage.py createsuperuser
```

5. API доступен по адресу: `http://localhost:8000/api/`

### Локальная разработка

1. Создайте виртуальное окружение:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Настройте PostgreSQL и обновите `.env` файл

4. Примените миграции:
```bash
python manage.py migrate
```

5. Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

6. Запустите сервер разработки:
```bash
python manage.py runserver
```

## API Endpoints

### Аутентификация

- `POST /api/auth/register/` - Регистрация нового пользователя
  ```json
  {
    "username": "user",
    "email": "user@example.com",
    "password": "SecurePass123!",
    "password2": "SecurePass123!"
  }
  ```
  Ответ:
  ```json
  {
    "user": {...},
    "refresh": "refresh_token",
    "access": "access_token"
  }
  ```

- `POST /api/auth/login/` - Получение JWT токенов
  ```json
  {
    "username": "user",
    "password": "SecurePass123!"
  }
  ```

- `POST /api/auth/refresh/` - Обновление access токена
  ```json
  {
    "refresh": "refresh_token"
  }
  ```

- `GET /api/auth/profile/` - Получение профиля пользователя (требует авторизации)
  ```bash
  Authorization: Bearer <access_token>
  ```

### Товары

- `GET /api/products/` - Список товаров
  - Query параметры:
    - `category` - Фильтр по категории
    - `min_price` - Минимальная цена
    - `max_price` - Максимальная цена
    - `search` - Поиск по названию и описанию
    - `ordering` - Сортировка (`name`, `-name`, `price`, `-price`)
    - `page` - Номер страницы
    - `page_size` - Размер страницы (по умолчанию 20, макс 100)

- `GET /api/products/{id}/` - Детальная информация о товаре

### Корзина

**Для аутентифицированных пользователей**: Используйте JWT токен в заголовке `Authorization: Bearer <token>`

**Для анонимных пользователей**: Используйте заголовок `X-Session-ID`

- `POST /api/cart/` - Добавить товар в корзину
  ```json
  {
    "product_id": 1,
    "quantity": 2
  }
  ```

- `GET /api/cart/` - Получить содержимое корзины

- `PUT /api/cart/{item_id}/` - Обновить количество товара
  ```json
  {
    "quantity": 5
  }
  ```

- `DELETE /api/cart/{item_id}/` - Удалить товар из корзины

## Документация API

После запуска приложения документация доступна по адресам:

- **Swagger UI**: http://localhost:8000/api/schema/swagger-ui/
- **ReDoc**: http://localhost:8000/api/schema/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## Примеры запросов

### Получить список товаров

```bash
curl "http://localhost:8000/api/products/?page=1&page_size=10"
```

### Фильтрация по категории

```bash
curl "http://localhost:8000/api/products/?category=Электроника"
```

### Поиск товаров

```bash
curl "http://localhost:8000/api/products/?search=товар"
```

### Сортировка по цене (по убыванию)

```bash
curl "http://localhost:8000/api/products/?ordering=-price"
```

### Добавить товар в корзину

```bash
curl -X POST "http://localhost:8000/api/cart/" \
  -H "X-Session-ID: my-unique-session-id" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'
```

### Просмотр корзины

```bash
curl "http://localhost:8000/api/cart/" \
  -H "X-Session-ID: my-unique-session-id"
```

## Админ-панель

Админ-панель Django доступна по адресу: http://localhost:8000/admin/

Здесь вы можете:
- Управлять товарами
- Просматривать корзины пользователей
- Управлять элементами корзины

## Структура проекта

```
product-catalog-api/
├── product_catalog/          # Django проект
│   ├── settings.py          # Настройки
│   ├── urls.py              # Главные URL
│   └── wsgi.py
├── catalog/                  # Основное приложение
│   ├── models.py            # Модели БД
│   ├── serializers.py       # DRF сериализаторы
│   ├── views.py             # API views
│   ├── urls.py              # URL маршруты
│   ├── filters.py           # Фильтры
│   ├── pagination.py        # Пагинация
│   └── admin.py             # Админ-панель
├── requirements.txt         # Python зависимости
├── Dockerfile              # Docker образ
├── docker-compose.yml      # Docker Compose конфигурация
├── .env.example            # Пример переменных окружения
└── README.md               # Документация
```

## Переменные окружения

Создайте файл `.env` со следующими переменными:

```env
DB_NAME=product_catalog
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432

SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080
```

## Тестирование

Запуск тестов:

```bash
# С Docker
docker-compose exec web python manage.py test

# Локально
python manage.py test
```

## Production Deployment

Для production окружения:

1. Установите `DEBUG=False` в `.env`
2. Сгенерируйте новый `SECRET_KEY`
3. Обновите `ALLOWED_HOSTS`
4. Настройте HTTPS
5. Используйте отдельную БД PostgreSQL
6. Настройте nginx как reverse proxy

## Лицензия

MIT

## Автор

Разработано в рамках тестового задания
