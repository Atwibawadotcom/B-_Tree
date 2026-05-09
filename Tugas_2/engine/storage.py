import json
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

class StorageEngine:

    @staticmethod
    def save(data, filename):

        full_path = os.path.join(BASE_DIR, filename)

        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, "w") as f:

            json.dump(data, f, indent=4)

    @staticmethod
    def load(filename):

        full_path = os.path.join(BASE_DIR, filename)

        if not os.path.exists(full_path):

            return {}

        with open(full_path, "r") as f:

            return json.load(f)