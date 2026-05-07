import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fsd_lab_project.settings')
django.setup()

from django.test import Client

c = Client()
urls = [
    '/mainpage/',
    '/studentlist/',
    '/courselist/',
    '/register/',
    '/enrolledlist/',
    '/generic-student-list/',
]

for u in urls:
    response = c.get(u)
    print(f"GET {u}: {response.status_code}")

# test post to register
response = c.post('/register/', {'student': 1, 'course': 1})
print(f"POST /register/: {response.status_code}")

# test post to enrolledlist
response = c.post('/enrolledlist/', {'course': 1})
print(f"POST /enrolledlist/: {response.status_code}")
