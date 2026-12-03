import random
import requests
import pytest
import allure
import logging


@allure.title("Создание студента")
def test_create_student():
    with allure.step("Создание студента"):
        number = random.randint(10000, 99999)
        data = {
            "email": f"ivan{number}@example.com",
            "gender": "male",
            "name": f"Ivan {number}",
            "phone_no": f"+799900{number}",
            "status": 1
        }
        response = requests.post("http://194.87.126.16/student", json=data, timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
        assert response.status_code == 200
    with allure.step("Проверка ответа"):
        answer = response.json()
        assert answer["message"] == "Student created successfully"
        assert answer["student"]["name"] == data["name"]
    with allure.step("Удаление"):
        requests.delete(f"http://194.87.126.16/student/{answer['student']['id']}", timeout=10)


@allure.title("Без обязательного поля студента создать нельзя")
@pytest.mark.parametrize("field", ["name", "email", "phone_no", "gender", "status"])
def test_create_without_field(field):
    with allure.step("Создание студента"):
        number = random.randint(10000, 99999)
        data = {
            "email": f"ivan{number}@example.com",
            "gender": "male",
            "name": f"Ivan {number}",
            "phone_no": f"+799900{number}",
            "status": 1
        }
        del data[field]
        response = requests.post("http://194.87.126.16/student", json=data, timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Проверка ответа"):
        answer = response.json()
        assert answer["status"] == 0
