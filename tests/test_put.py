import requests
import pytest
import allure

def test_update_student(student):
    data = {
        "name": "New Name",
        "email": "new@example.com",
        "gender": "female",
        "status": 0
    }
    for attempt in range(20):
        response = requests.put(f"http://194.87.126.16/student/{student['id']}", json=data, timeout=10)
        answer = response.json()
        if answer["status"] == 1:
            break
    assert answer["message"] == "Student updated successfully"
    assert response.status_code == 200
    for attempt in range(20):
        response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
        check = response.json()
        if "student" in check and check["student"]["name"] == data["name"]:
            break
    assert check["student"]["name"] == data["name"]
    assert check["student"]["email"] == data["email"]
    assert check["student"]["status"] == data["status"]


@pytest.mark.xfail(reason="После изменения не сохраняется gender")
def test_update_gender(student):
    data = {
        "name": "New Name",
        "email": "new@example.com",
        "gender": "female",
        "status": 0
    }
    for attempt in range(20):
        response = requests.put(f"http://194.87.126.16/student/{student['id']}", json=data, timeout=10)
        answer = response.json()
        if answer["status"] == 1:
            break
    assert answer["message"] == "Student updated successfully"
    assert response.status_code == 200
    for attempt in range(20):
        response = requests.get(f"http://194.87.126.16/student/{student['id']}", timeout=10)
        check = response.json()
        if "student" in check and check["student"]["name"] == data["name"]:
            break
    assert check["student"]["gender"] == data["gender"]