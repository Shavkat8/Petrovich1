import pytest
import allure

from students_api import new_student_data


@allure.title("Создание студента")
def test_create_student(api):
    with allure.step("Создание студента"):
        data = new_student_data()
        response = api.create_student(data)
        assert response.status_code == 200
    with allure.step("Проверка ответа"):
        answer = response.json()
        assert answer["message"] == "Student created successfully"
        assert answer["student"]["name"] == data["name"]
    with allure.step("Удаление"):
        api.delete_student(answer["student"]["id"])


@allure.title("Без обязательного поля студента создать нельзя")
@pytest.mark.parametrize("field", ["name", "email", "phone_no", "gender", "status"])
def test_create_without_field(api, field):
    with allure.step("Создание студента"):
        data = new_student_data()
        del data[field]
        response = api.create_student(data)
    with allure.step("Проверка ответа"):
        answer = response.json()
        assert answer["status"] == 0
