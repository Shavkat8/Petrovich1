import pytest
import requests
import allure


def test_students_list():
    response = requests.get("http://194.87.126.16/student", timeout=10)
    assert response.status_code == 200
    answer = response.json()
    assert answer["status"] == 1
    assert len(answer["students"]) > 0


@pytest.mark.xfail(reason="Созданный студент находится не всегда")
def test_get_student(student):
    response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
    assert response.status_code == 200
    answer = response.json()
    assert answer["student"]["name"] == student["name"]


def test_get_unknown_student():
    response = requests.get("http://194.87.126.16/student/99999999", timeout=10)
    answer = response.json()
    assert answer["message"] == "Student not found"