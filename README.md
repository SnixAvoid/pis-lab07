# Лабораторная работа №7

На /students/ работают фильтры по группе и среднему баллу. В архиве кнопка «Свернуть» скрывает текст выбранной записи.

## Запуск

```
python -m pip install -r requirements.txt
cd blog
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Откройте http://127.0.0.1:8000/.
