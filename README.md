# Минисервис публикаций (Django)

Маршруты (HTML):
- `/articles/` — список статей
- `/articles/create/` — создание статьи
- `/articles/<id>/edit/` — редактирование статьи

Маршруты (JSON API):
- `GET /api/articles/` — список статей
- `POST /api/articles/` — создание статьи (`{"title": "...", "content": "..."}`)
- `GET /api/articles/<id>/` — получение статьи по ID
- `PUT` / `PATCH /api/articles/<id>/` — редактирование статьи по ID

## Запуск
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
