"""
Login/signup logic
"""

users_db = {}

def signup(username, password):
    if username in users_db:
        return False
    users_db[username] = password
    return True

def login(username, password):
    return users_db.get(username) == password