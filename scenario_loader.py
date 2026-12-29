import json


def load_scenario(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        scenario = json.load(file)

    return scenario