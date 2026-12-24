import json

from collect.api import call
from common import DATA


def rated_list():
    path = DATA / "rated_list.json"

    if path.exists():
        return json.loads(path.read_text())

    print("Hamma foydalanuvchilar ro'yxati yuklanmoqda, biroz kuting...")

    users = []
    for u in call("user.ratedList", activeOnly="false", includeRetired="true"):
        users.append({"handle": u["handle"], "rating": u.get("rating", 0)})

    DATA.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(users))

    return users


def download_problems():
    path = DATA / "problems.json"

    if path.exists():
        return

    problems = {}
    for p in call("problemset.problems")["problems"]:
        if "contestId" in p:
            key = f"{p['contestId']}{p['index']}"
            problems[key] = {"rating": p.get("rating"), "tags": p.get("tags", [])}
    path.write_text(json.dumps(problems))
