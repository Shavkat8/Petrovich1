import requests
import pytest
import logging
import allure


@allure.title("Удаление студента")
def test_delete_student(student):
    with allure.step("Удаление студента"):
        response = requests.delete(f"http://194.87.126.16/student/{student['id']}", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["message"] == "Student deleted successfully"


@allure.title("После удаления студент не находится")
@pytest.mark.xfail(reason="Удалённый студент иногда находится")
def test_deleted_student_not_found(student):
    with allure.step("Удаление студента"):
        response = requests.delete(f"http://194.87.126.16/student/{student['id']}", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Запрос студента"):
        response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
        check = response.json()
    with allure.step("Студента в ответе нет"):
        assert "student" not in check


@allure.title("Несуществующего студента удалить нельзя")
@pytest.mark.xfail(reason="Удаление несуществующего студента проходит успешно")
def test_delete_unknown_student():
    with allure.step("Удаляем студента которого нет"):
        response = requests.delete("http://194.87.126.16/student/99999999", timeout=10)
        logging.info(f"Ответ сервера: {response.text}")
    with allure.step("Проверка ответа"):
        assert response.status_code == 200
        answer = response.json()
        assert answer["status"] == 0