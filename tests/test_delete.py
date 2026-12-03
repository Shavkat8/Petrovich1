import pytest
import allure


@allure.title("Удаление студента")
def test_delete_student(api, student):
    with allure.step("Удаление студента"):
        response = api.delete_student(student["id"])
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["message"] == "Student deleted successfully"


@allure.title("После удаления студент не находится")
@pytest.mark.xfail(reason="Удалённый студент иногда находится")
def test_deleted_student_not_found(api, student):
    with allure.step("Удаление студента"):
        response = api.delete_student(student["id"])
    with allure.step("Запрос студента"):
        response = api.get_student(student["id"])
        check = response.json()
    with allure.step("Студента в ответе нет"):
        assert "student" not in check


@allure.title("Несуществующего студента удалить нельзя")
@pytest.mark.xfail(reason="Удаление несуществующего студента проходит успешно")
def test_delete_unknown_student(api):
    with allure.step("Удаляем студента которого нет"):
        response = api.delete_student(99999999)
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["status"] == 0