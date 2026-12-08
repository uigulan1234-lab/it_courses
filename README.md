# Лендинг IT-курсов (Django)

Сайт со списком курсов по программированию и отдельной страницей каждого курса.

## Запуск (нужен Python 3.10 или новее)

```bash
git clone <https://github.com/uigulan1234-lab/it_courses>
cd it_courses
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata courses     # демонстрационные курсы
python manage.py createsuperuser
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/ , админка: http://127.0.0.1:8000/admin/

## Реализованные функции

- главная страница со списком курсов из базы данных;
- страница курса;
- управление курсами через Django Admin (поиск и фильтр);
- наследование шаблонов, CSS, изображения.

## Скриншоты

**Главная страница**

![Главная страница](screenshots/home.png)

**Страница курса**

![Страница курса](screenshots/detail.png)

**Главная страница админки**

![Главная страница админки](screenshots/admin_index.png)

**Список курсов в админке**

![Список курсов в админке](screenshots/admin_list.png)
