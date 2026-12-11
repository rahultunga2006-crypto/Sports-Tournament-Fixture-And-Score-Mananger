# Round-Robin Tournament Fixture and Points Table Manager (RRTFTPM)

**Course:** IT Workshop (Sci Lab/MATLAB/Python/R) — `PCC CS(AIML)393`  
**Academic Session:** 2026–2027  
**Student Name:** Rahul Tunga  
**University Roll Number:** 1213254654  
**Lab Group:** Group A  

---

## 1. Project Files & Organization
```text
RRTFTPM_Project/
├── tournament_manager.py   # Entry file: main CLI menu loop & dispatcher
├── tournament_ops.py       # Supporting module: teams, fixtures, scores, search & points table
├── storage.py              # Supporting module: JSON persistence & corruption recovery
├── config.py               # Configuration file & scoring parameters
├── tournament_data.json    # Sample input dataset & persistent storage file
├── requirements.txt        # Software versions & dependency information
└── README.md               # Setup instructions, run steps & expected sample output
```

---

## 2. Software Versions & Dependencies
* **Language / Runtime:** Python `3.8+` (Tested on Python `3.11`)
* **Libraries / Modules Used:** Python Standard Library only (`json`, `os`, `itertools`)
* **External Dependencies:** None (no `pip install` needed)

---

## 3. Setup & Execution Steps
1. Verify that **Python 3.8 or higher** is installed:
   ```bash
   python --version
   ```
2. Open a terminal or command prompt inside the `RRTFTPM_Project` directory:
   ```bash
   cd RRTFTPM_Project
   ```
3. **Entry File:** `tournament_manager.py`
4. Run the application from the start:
   ```bash
   python tournament_manager.py
   ```
5. *(Optional)* The included `tournament_data.json` contains a sample dataset (`inter collage football club`). To start fresh from scratch during demonstration, choose **Option `9` (Reset Data)** and enter `y`.

---

## 4. Expected Sample Output

### A. Main Menu & Fixtures View (Option `5`)
```text
============================================
 inter collage football club
============================================
1. Set Tournament Name
2. Add Team
3. View Teams
4. Generate Round-Robin Fixtures
5. View Fixtures
6. Record Match Score
7. View Points Table
8. Search Fixtures by Team
9. Reset Data
0. Exit
Select an option (0-9): 5

inter collage football club Fixtures
ID   | Team A               | Result      | Team B               | Status
--------------------------------------------------------------------------
1    | striker1             |    2 - 1    | striker 2            | Completed
2    | striker1             |    1 - 1    | striker3             | Completed
3    | striker 2            |     vs      | striker3             | Scheduled
```

### B. Computed Points Table (Option `7`)
```text
Select an option (0-9): 7

inter collage football club - Points Table
Pos  | Team                 | P  | W  | D  | L  | GF  | GA  | GD   | Pts
----------------------------------------------------------------------------
1    | striker1             | 2  | 1  | 1  | 0  | 3   | 2   | +1   | 4  
2    | striker3             | 1  | 0  | 1  | 0  | 1   | 1   | +0   | 1  
3    | striker 2            | 1  | 0  | 0  | 1  | 1   | 2   | -1   | 0  
```
