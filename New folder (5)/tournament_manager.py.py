"""
Main entry file for the Round-Robin Tournament Fixture and Points Table Manager.
Course: IT Workshop (PCC CS(AIML)393)
Student: Rahul Tunga | Roll No: 1213254654 | Group: A
"""

from storage import load_data
from tournament_ops import (
    add_team,
    display_points_table,
    generate_fixtures,
    record_score,
    reset_data,
    search_by_team,
    setup_tournament,
    view_fixtures,
    view_teams,
)


def run_menu():
    data = load_data()
    while True:
        print("\n" + "=" * 44)
        print(f" {data['tournament_name']}")
        print("=" * 44)
        print("1. Set Tournament Name")
        print("2. Add Team")
        print("3. View Teams")
        print("4. Generate Round-Robin Fixtures")
        print("5. View Fixtures")
        print("6. Record Match Score")
        print("7. View Points Table")
        print("8. Search Fixtures by Team")
        print("9. Reset Data")
        print("0. Exit")
        choice = input("Select an option (0-9): ").strip()
        actions = {
            "1": lambda: setup_tournament(data),
            "2": lambda: add_team(data),
            "3": lambda: view_teams(data),
            "4": lambda: generate_fixtures(data),
            "5": lambda: view_fixtures(data),
            "6": lambda: record_score(data),
            "7": lambda: display_points_table(data),
            "8": lambda: search_by_team(data),
            "9": lambda: reset_data(data),
        }
        if choice == "0":
            print("Thanks!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid option, Please enter 0 through 9.")


if __name__ == "__main__":
    run_menu()
