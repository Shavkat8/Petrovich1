import requests
import pytest
import allure
import logging


@allure.title("Тест меняет студента")
def test_update_student(student):
    with allure.step("Изменения студента"):
        data = {
            "name": "New Name",
            "email": "new@example.com",
            "gender": "female",
            "status": 0
        }
        for attempt in range(20):
            response = requests.put(f"http://194.87.126.16/student/{student['id']}", json=data, timeout=10)
            logging.info(f"Ответ сервера: {response.text}")
            answer = response.json()
            if answer["status"] == 1:
                break
    with allure.step("Проверка ответа"):
        assert answer["message"] == "Student updated successfully"
        assert response.status_code == 200
    with allure.step("Повторный запрос студента"):
        for attempt in range(20):
            response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
            logging.info(f"Ответ сервера: {response.text}")
            check = response.json()
            if "student" in check and check["student"]["name"] == data["name"]:
                break
    with allure.step("Проверка, что изменения сохранились"):
        assert check["student"]["name"] == data["name"]
        assert check["student"]["email"] == data["email"]
        assert check["student"]["status"] == data["status"]



@allure.title("Тест меняет пол студента")
@pytest.mark.xfail(reason="После изменения не сохраняется gender")
def test_update_gender(student):
    with allure.step("Изменения студента"):
        data = {
            "name": "New Name",
            "email": "new@example.com",
            "gender": "female",
            "status": 0
        }
        for attempt in range(20):
            response = requests.put(f"http://194.87.126.16/student/{student['id']}", json=data, timeout=10)
            logging.info(f"Ответ сервера: {response.text}")
            answer = response.json()
            if answer["status"] == 1:
                break
    with allure.step("Проверка ответа"):
        assert answer["message"] == "Student updated successfully"
        assert response.status_code == 200
    with allure.step("Повторный запрос студента"):
        for attempt in range(20):
            response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
            logging.info(f"Ответ сервера: {response.text}")
            check = response.json()
            if "student" in check and check["student"]["name"] == data["name"]:
                break
    with allure.step("Проверка, что изменения сохранились"):
        assert check["student"]["gender"] == data["gender"]