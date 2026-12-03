import logging
import random

import requests


def new_student_data():
    number = random.randint(10000, 99999)
    return {
        "email": f"ivan{number}@example.com",
        "gender": "male",
        "name": f"Ivan {number}",
        "phone_no": f"+799900{number}",
        "status": 1
    }


class StudentsApi:
    url = "http://194.87.126.16/student"

    def send(self, method, path="", data=None):
        logging.info(f"Запрос: {method} {self.url}{path}, данные: {data}")
        response = requests.request(method, f"{self.url}{path}", json=data, timeout=10)
        logging.info(f"Ответ сервера: {response.status_code} {response.text}")
        return response

    def get_students(self):
        return self.send("GET")

    def get_student(self, student_id):
        return self.send("GET", f"/{student_id}")

    def create_student(self, data):
        return self.send("POST", data=data)

    def update_student(self, student_id, data):
        return self.send("PUT", f"/{student_id}", data)

    def delete_student(self, student_id):
        return self.send("DELETE", f"/{student_id}")
