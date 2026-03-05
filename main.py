import requests

URL = "http://localhost:8000"
AUTH_LOGIN = "/auth/login/"
AUTH_SIGNUP = "/auth/signup"
CREATE_USER = "/users/"
LIST_USERS = "/users?skip=0&limit=10"

admin_data = {
    "username": "admin@demo.com",
    "password": "admin123"
}

support_users_data = {
    "email": "obalderrama@airline.com",
    "password": "Oscar123",
    "full_name": "Oscar Martin Balderrama Vaca",
    "role": "admin"
}

def login_as_admin():
    response = requests.post(URL + AUTH_LOGIN, data=admin_data)
    return response.json()

def signup_support_user(support_data):
    response = requests.post(URL + AUTH_SIGNUP, json=support_data)
    return response.json()

print(signup_support_user(support_users_data))
print(login_as_admin())
