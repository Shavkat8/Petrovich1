import requests
import pytest


def test_delete_student(student):
    response = requests.delete(f"http://194.87.126.16/student/{student['id']}", timeout=10)
    assert response.status_code == 200
    answer = response.json()
    assert answer["message"] == "Student deleted successfully"


@pytest.mark.xfail(reason="Удалённый студент иногда находится")
def test_deleted_student_not_found(student):
    response = requests.delete(f"http://194.87.126.16/student/{student['id']}", timeout=10)
    response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
    check = response.json()
    assert "student" not in check


@pytest.mark.xfail(reason="Удаление несуществующего студента проходит успешно")
def test_delete_unknown_student():
    response = requests.delete("http://194.87.126.16/student/99999999", timeout=10)
    answer = response.json()
    assert answer["status"] == 0
