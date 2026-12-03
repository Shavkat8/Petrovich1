import random
import pytest
import requests

@pytest.fixture
def student():
    number = random.randint(10000, 99999)
    data = {
        "email": f"ivan{number}@example.com",
        "gender": "male",
        "name": f"Ivan {number}",
        "phone_no": f"+799900{number}",
        "status": 1
    }
    response = requests.post("http://194.87.126.16/student", json=data, timeout=10)
    new_student = response.json()["student"]
    yield new_student
    requests.delete(f"http://194.87.126.16/student/{new_student['id']}", timeout=10)