import json
import os

DATA_DIR = "data"

def path_in_data(filename):
    return os.path.join(DATA_DIR, filename)

def load_json(filename):
    path = path_in_data(filename)
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(filename, data):
    path = path_in_data(filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def ask_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except:
            print("Veuillez entrer un nombre valide.")

def ask_str(prompt, allow_empty=False):
    while True:
        s = input(prompt).strip()
        if s or allow_empty:
            return s
        print("Ce champ est obligatoire.")
