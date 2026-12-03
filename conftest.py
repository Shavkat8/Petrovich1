import pytest

from students_api import StudentsApi, new_student_data


@pytest.fixture
def api():
    return StudentsApi()


@pytest.fixture
def student(api):
    response = api.create_student(new_student_data())
    new_student = response.json()["student"]
    yield new_student
    api.delete_student(new_student["id"])
