import pytest
import allure


@allure.title("Тест получает список студентов")
def test_students_list(api):
    with allure.step("тест получает список студентов"):
        response = api.get_students()
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["status"] == 1
        assert len(answer["students"]) > 0


@allure.title("Тест ищет одного студента по id")
@pytest.mark.xfail(reason="Созданный студент находится не всегда")
def test_get_student(api, student):
    with allure.step("Тест ищет одного студента по id"):
        response = api.get_student(student["id"])
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["student"]["name"] == student["name"]


@allure.title("Тест ищет студента, которого нет")
def test_get_unknown_student(api):
    with allure.step("Тест ищет студента, которого нет"):
        response = api.get_student(99999999)
    with allure.step("Проверка ответа"):
        answer = response.json()
        assert answer["message"] == "Student not found"
