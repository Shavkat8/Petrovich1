import requests


def test_students_list():
    response = requests.get("http://194.87.126.16/student", timeout=10)
    assert response.status_code == 200
