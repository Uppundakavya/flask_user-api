import requests

BASE_URL = "http://127.0.0.1:5000"

# 1. Create a new user
response = requests.post(f"{BASE_URL}/users", json={
    "id": "1",
    "name": "John Doe",
    "email": "john@example.com"
})
print("Create User:", response.json())

# 2. Get all users
response = requests.get(f"{BASE_URL}/users")
print("All Users:", response.json())

# 3. Get single user
response = requests.get(f"{BASE_URL}/users/1")
print("Single User:", response.json())

# 4. Update user
response = requests.put(f"{BASE_URL}/users/1", json={
    "name": "John Smith",
    "email": "johnsmith@example.com"
})
print("Update User:", response.json())

# 5. Delete user
response = requests.delete(f"{BASE_URL}/users/1")
print("Delete User:", response.json())

# 6. Check users after delete
response = requests.get(f"{BASE_URL}/users")
print("Users After Delete:", response.json())
