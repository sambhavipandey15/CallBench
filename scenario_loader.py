import json


def load_scenario(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            scenario = json.load(file)

    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"Scenario file not found: {file_path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in scenario file: {file_path}"
        ) from error

    if not isinstance(scenario, dict):
        raise ValueError("Scenario must be a JSON object")

    required_keys = ["ground_truth", "fields", "test_cases"]

    for key in required_keys:
        if key not in scenario:
            raise ValueError(
                f"Missing required scenario key: {key}"
            )

    return scenario