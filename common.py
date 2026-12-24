import gzip
import json
from collections import namedtuple
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"
USERS_DIR = DATA / "users"
OUT = ROOT / "out"

DAY = 24 * 60 * 60

Contest = namedtuple("Contest", "time id old_rating new_rating")
Submission = namedtuple("Submission", "time verdict contest index kind tests")


def stop_if_no_data():
    has_lists = (DATA / "problems.json").exists() and (DATA / "rated_list.json").exists()
    has_users = any(USERS_DIR.glob("*.json.gz"))
    if not has_lists or not has_users:
        raise SystemExit("Avval ma'lumot yig'ing: python -m collect --users 3000")


def load_problems():
    return json.loads((DATA / "problems.json").read_text())


def load_user(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        user = json.load(f)
    contests = [Contest(*row) for row in sorted(user["rating"])]
    submissions = [Submission(*row) for row in sorted(user["subs"])]
    return user["handle"], contests, submissions
