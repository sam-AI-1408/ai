import os
import json

QUEST_DIR = os.path.join(os.path.dirname(__file__), 'data', 'quests')

# Ensure the quests folder exists
os.makedirs(QUEST_DIR, exist_ok=True)

def load_quests(username):
    file_path = os.path.join(QUEST_DIR, f'{username}_quests.json')
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    else:
        return []  # Return empty quest list if file doesn't exist

def save_quests(username, quests):
    file_path = os.path.join(QUEST_DIR, f'{username}_quests.json')
    with open(file_path, 'w') as f:
        json.dump(quests, f, indent=4)

# Optional helper to initialize sample quests
def create_sample_quests(username):
    sample_quests = [
        {"id": 1, "title": "Study for 1 hour", "completed": False},
        {"id": 2, "title": "Complete Python module", "completed": False},
    ]
    save_quests(username, sample_quests)
