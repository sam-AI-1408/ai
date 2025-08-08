import json
import os

XP_FILE = 'data/xp.json'

def get_xp(username):
    if not os.path.exists(XP_FILE):
        return 0
    with open(XP_FILE, 'r') as f:
        data = json.load(f)
    return data.get(username, 0)

def add_xp(username, xp_to_add):
    xp = get_xp(username) + xp_to_add
    save_xp(username, xp)

def save_xp(username, xp):
    if not os.path.exists(XP_FILE):
        with open(XP_FILE, 'w') as f:
            json.dump({}, f)
    with open(XP_FILE, 'r') as f:
        data = json.load(f)
    data[username] = xp
    with open(XP_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_level(username):
    xp = get_xp(username)
    return xp // 100  # Every 100 XP = 1 Level
