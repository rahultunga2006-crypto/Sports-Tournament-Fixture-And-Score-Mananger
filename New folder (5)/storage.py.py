"""
Storage module for loading and saving tournament data in JSON format.
"""

import json
import os
from config import DATA_FILE, DEFAULT_TOURNAMENT_NAME


def load_data():
    """Safely load tournament data from JSON, recovering if missing or corrupted."""
    default_data = {
        "tournament_name": DEFAULT_TOURNAMENT_NAME,
        "teams": [],
        "fixtures": []
    }
    if not os.path.exists(DATA_FILE):
        return default_data
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            loaded = json.load(file)
            if isinstance(loaded, dict):
                return {
                    "tournament_name": loaded.get("tournament_name", default_data["tournament_name"]),
                    "teams": list(loaded.get("teams", [])),
                    "fixtures": list(loaded.get("fixtures", []))
                }
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read saved data cleanly. Starting fresh.")
    return default_data


def save_data(data):
    """Save current tournament data to JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
