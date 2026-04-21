import requests

BASE = "http://localhost:8000"


def validate_api():
    try:
        r = requests.post(f"{BASE}/notes", json={"content": "hello"})
        note = r.json()
        note_id = note["id"]

        requests.get(f"{BASE}/notes")
        requests.put(f"{BASE}/notes/{note_id}", json={"content": "updated"})
        requests.delete(f"{BASE}/notes/{note_id}")

        return True, ""

    except Exception as e:
        return False, str(e)