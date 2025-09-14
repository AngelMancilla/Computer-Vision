import json
from datetime import datetime

DB_FILE = 'db.json'

def load_db():
    try:
        with open(DB_FILE, 'r') as f:
            data = json.load(f)
            if 'users' not in data:
                data['users'] = []
            return data
    except FileNotFoundError:
        return {'users': []}
    except json.JSONDecodeError:
        return {'users': []}

def save_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=4)

def add_user(username, encrypted_image):
    data = load_db()

    if any(user['username'] == username for user in data['users']):
        return False

    new_user = {
        'username': username,
        'encrypted_image': encrypted_image,
        'enrolled_at': datetime.now().isoformat()
    }

    data['users'].append(new_user)
    save_db(data)
    return True
    

def get_user(username):
    data = load_db()
    return next((user for user in data['users'] if user['username'] == username), None)

def is_user_enrolled(username):
    return get_user(username) is not None
    
    