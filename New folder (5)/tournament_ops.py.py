"""
Core tournament operations: team setup, round-robin fixture generation,
score recording, fixture search, and points table calculation.
"""

from itertools import combinations
from config import MIN_TEAMS_FOR_FIXTURES, POINTS_DRAW, POINTS_LOSS, POINTS_WIN
from storage import save_data


def setup_tournament(data):
    name = input("Enter Tournament Name: ").strip()
    if name:
        data["tournament_name"] = name
        save_data(data)
        print(f"Tournament name updated to: {name}")
    else:
        print("Tournament name cannot be empty.")


def add_team(data):
    if data["fixtures"]:
        print("Note: Fixtures already exist. Generate new fixtures after adding teams if needed.")
    team_name = input("Enter Team Name: ").strip()
    if not team_name:
        print("Team name cannot be empty.")
        return
    if any(t.lower() == team_name.lower() for t in data["teams"]):
        print(f"Team '{team_name}' is already registered.")
        return
    data["teams"].append(team_name)
    save_data(data)
    print(f"Added team: {team_name}")


def view_teams(data):
    teams = data["teams"]
    print(f"\nRegistered Teams ({len(teams)})")
    if not teams:
        print("No teams added yet.")
        return
    for i, team in enumerate(teams, start=1):
        print(f"{i}. {team}")


def generate_fixtures(data):
    teams = data["teams"]
    if len(teams) < MIN_TEAMS_FOR_FIXTURES:
        print(f"Please add at least {MIN_TEAMS_FOR_FIXTURES} teams before generating fixtures.")
        return
    if data["fixtures"]:
        confirm = input("Existing fixtures and scores will be overwritten. Continue? (y/n): ").strip().lower()
        if confirm != "y":
            print("Fixture generation cancelled.")
            return
    fixtures = []
    for match_id, (team_a, team_b) in enumerate(combinations(teams, 2), start=1):
        fixtures.append({
            "match_id": match_id,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": None,
            "score_b": None,
            "status": "Scheduled"
        })
    data["fixtures"] = fixtures
    save_data(data)
    print(f"Generated {len(fixtures)} Round-Robin fixtures.")


def view_fixtures(data, filter_team=None):
    fixtures = data["fixtures"]
    if not fixtures:
        print("No fixtures generated yet.")
        return
    print(f"\n{data['tournament_name']} Fixtures")
    print(f"{'ID':<4} | {'Team A':<20} | {'Result':<11} | {'Team B':<20} | {'Status'}")
    print("-" * 74)
    matches_shown = 0
    for m in fixtures:
        if filter_team and filter_team.lower() not in (m["team_a"].lower(), m["team_b"].lower()):
            continue
        matches_shown += 1
        if m["status"] == "Completed" and m["score_a"] is not None and m["score_b"] is not None:
            result = f"{m['score_a']} - {m['score_b']}"
        else:
            result = "vs"
        print(f"{m['match_id']:<4} | {m['team_a']:<20} | {result:^11} | {m['team_b']:<20} | {m['status']}")
    if matches_shown == 0:
        print(f"No matches found matching '{filter_team}'.")


def record_score(data):
    if not data["fixtures"]:
        print("No fixtures available. Generate fixtures first.")
        return
    view_fixtures(data)
    raw_id = input("\nEnter Match ID: ").strip()
    if not raw_id.isdigit():
        print("Please enter a valid numeric Match ID.")
        return
    match_id = int(raw_id)
    target = next((m for m in data["fixtures"] if m["match_id"] == match_id), None)
    if not target:
        print(f"No match found with ID {match_id}.")
        return
    try:
        score_a = int(input(f"Enter score for {target['team_a']}: ").strip())
        score_b = int(input(f"Enter score for {target['team_b']}: ").strip())
    except ValueError:
        print("Scores must be whole numbers.")
        return
    if score_a < 0 or score_b < 0:
        print("Scores cannot be negative.")
        return
    target["score_a"] = score_a
    target["score_b"] = score_b
    target["status"] = "Completed"
    save_data(data)
    print(f"Saved result -> Match {match_id}: {target['team_a']} {score_a} - {score_b} {target['team_b']}")


def display_points_table(data):
    teams = data["teams"]
    if not teams:
        print("No teams registered yet.")
        return
    table = {
        team: {
            "Played": 0, "won": 0, "draw": 0, "lost": 0,
            "goals for": 0, "goals against": 0,
            "goal difference": 0, "Points": 0
        }
        for team in teams
    }
    for m in data["fixtures"]:
        if m.get("status") != "Completed":
            continue
        ta, tb = m.get("team_a"), m.get("team_b")
        sa, sb = m.get("score_a"), m.get("score_b")
        if ta not in table or tb not in table or sa is None or sb is None:
            continue
        table[ta]["Played"] += 1
        table[tb]["Played"] += 1
        table[ta]["goals for"] += sa
        table[ta]["goals against"] += sb
        table[tb]["goals for"] += sb
        table[tb]["goals against"] += sa
        if sa > sb:
            table[ta]["won"] += 1
            table[ta]["Points"] += POINTS_WIN
            table[tb]["lost"] += 1
            table[tb]["Points"] += POINTS_LOSS
        elif sb > sa:
            table[tb]["won"] += 1
            table[tb]["Points"] += POINTS_WIN
            table[ta]["lost"] += 1
            table[ta]["Points"] += POINTS_LOSS
        else:
            table[ta]["draw"] += 1
            table[tb]["draw"] += 1
            table[ta]["Points"] += POINTS_DRAW
            table[tb]["Points"] += POINTS_DRAW

    for stats in table.values():
        stats["goal difference"] = stats["goals for"] - stats["goals against"]

    ranked = sorted(
        table.items(),
        key=lambda item: (
            item[1]["Points"],
            item[1]["goal difference"],
            item[1]["goals for"]
        ),
        reverse=True
    )
    print(f"\n{data['tournament_name']} - Points Table")
    print(f"{'Pos':<4} | {'Team':<20} | {'P':<2} | {'W':<2} | {'D':<2} | {'L':<2} | {'GF':<3} | {'GA':<3} | {'GD':<4} | {'Pts':<3}")
    print("-" * 76)

    for pos, (team, s) in enumerate(ranked, start=1):
        gd_str = f"{s['goal difference']:+d}"
        print(
            f"{pos:<4} | {team:<20} | {s['Played']:<2} | "
            f"{s['won']:<2} | {s['draw']:<2} | {s['lost']:<2} | "
            f"{s['goals for']:<3} | {s['goals against']:<3} | "
            f"{gd_str:<4} | {s['Points']:<3}"
        )


def search_by_team(data):
    query = input("Enter team name to search fixtures: ").strip()
    if not query:
        print("Please enter a team name.")
        return
    view_fixtures(data, filter_team=query)


def reset_data(data):
    confirm = input("Delete all teams and fixtures? (y/n): ").strip().lower()
    if confirm == "y":
        data["teams"] = []
        data["fixtures"] = []
        save_data(data)
        print("Tournament data cleared.")
    else:
        print("Reset cancelled.")
