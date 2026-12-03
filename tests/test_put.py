import requests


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
