from pathlib import Path

RULES_DIR = Path(__file__).parent.parent / "rules"

def load_csv_rules():
    rules = {}

    for csv_file in RULES_DIR.glob("*.csv"):
        category = csv_file.stem  # task, person, date, priority

        rules[category] = [
            line.strip().lower()
            for line in csv_file.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

    return rules
