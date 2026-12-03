# Проект автотестов  - Петрович
Проверка API запросов по студентам

GET - Получить список студентов

POST - Создать нового студента

DELETE - Удалить студента

PUT - Обновить данные студента

## Установка
pip install -r requirements.txt

## Запуск тестов
python -m pytest --alluredir=allure-results --clean-alluredir

## Отчёт Allure
allure serve allure-results

## Известные баги
Часть тестов помечена xfail из-за багов сервера, а сами баги описаны в отдельном документе.