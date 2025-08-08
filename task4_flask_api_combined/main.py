from flask import Flask, request, jsonify
import threading
import time
import requests

app = Flask(__name__)

# In-memory storage
users = {}

# Home route
@app.route('/', methods=['GET'])
def home():
    return "<h1>Welcome to Flask User API</h1><p>Use /users to see all users.</p>"

# Create a new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or 'id' not in data or 'name' not in data:
        return jsonify({'error': 'Invalid data'}), 400
    user_id = data['id']
    if user_id in users:
        return jsonify({'error': 'User already exists'}), 400
    users[user_id] = {'name': data['name'], 'email': data.get('email', '')}
    return jsonify({'message': 'User created successfully'}), 201

# Get all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# Get single user
@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(users[user_id]), 200

# Update user
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    data = request.get_json()
    users[user_id].update({
        'name': data.get('name', users[user_id]['name']),
        'email': data.get('email', users[user_id]['email'])
    })
    return jsonify({'message': 'User updated successfully'}), 200

# Delete user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    del users[user_id]
    return jsonify({'message': 'User deleted successfully'}), 200

# Function to run tests after a short delay
def run_tests():
    time.sleep(1)  # Wait for server to start
    BASE_URL = "http://127.0.0.1:5000"

    print("\n--- Running API Tests ---")

    # 1. Create a new user
    r = requests.post(f"{BASE_URL}/users", json={
        "id": "1", "name": "John Doe", "email": "john@example.com"
    })
    print("Create User:", r.json())

    # 2. Get all users
    r = requests.get(f"{BASE_URL}/users")
    print("All Users:", r.json())

    # 3. Get single user
    r = requests.get(f"{BASE_URL}/users/1")
    print("Single User:", r.json())

    # 4. Update user
    r = requests.put(f"{BASE_URL}/users/1", json={
        "name": "John Smith", "email": "johnsmith@example.com"
    })
    print("Update User:", r.json())

    # 5. Delete user
    r = requests.delete(f"{BASE_URL}/users/1")
    print("Delete User:", r.json())

    # 6. Check users after delete
    r = requests.get(f"{BASE_URL}/users")
    print("Users After Delete:", r.json())

    print("--- Tests Completed ---\n")
    print("Server is still running. Open http://127.0.0.1:5000/ in your browser.")

if __name__ == '__main__':
    # Run tests in background after starting the server
    threading.Thread(target=run_tests).start()
    app.run(debug=True)
