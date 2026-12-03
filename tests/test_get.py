import pytest
import requests
import allure
import logging


@allure.title("Тест получает список студентов")
def test_students_list():
    with allure.step("тест получает список студентов"):
        response = requests.get("http://194.87.126.16/student", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["status"] == 1
        assert len(answer["students"]) > 0


@allure.title("Тест ищет одного студента по id")
@pytest.mark.xfail(reason="Созданный студент находится не всегда")
def test_get_student(student):
    with allure.step("Тест ищет одного студента по id"):
        response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["student"]["name"] == student["name"]


@allure.title("Тест ищет студента, которого нет")
def test_get_unknown_student():
    with allure.step("Тест ищет студента, которого нет"):
        response = requests.get("http://194.87.126.16/student/99999999", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Проверка ответа"):
        answer = response.json()
        assert answer["message"] == "Student not found"