import random
import requests
import pytest
import allure


@allure.title("Создание студента")
def test_create_student():
    number = random.randint(10000, 99999)
    data = {
        "email": f"ivan{number}@example.com",
        "gender": "male",
        "name": f"Ivan {number}",
        "phone_no": f"+799900{number}",
        "status": 1
    }
    response = requests.post("http://194.87.126.16/student", json=data, timeout=10)
    assert response.status_code == 200

    answer = response.json()
    assert answer["message"] == "Student created successfully"
    assert answer["student"]["name"] == data["name"]
    requests.delete(f"http://194.87.126.16/student/{answer['student']['id']}", timeout=10)


@pytest.mark.parametrize("field", ["name", "email", "phone_no", "gender", "status"])
def test_create_without_field(field):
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
    answer = response.json()
    assert answer["status"] == 0
