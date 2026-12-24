import gzip
import json

from collect.api import call
from common import USERS_DIR


def short_rating(r):
    return [r["ratingUpdateTimeSeconds"], r["contestId"], r["oldRating"], r["newRating"]]


def short_submission(s):
    p = s["problem"]
    return [
        s["creationTimeSeconds"],
        s.get("verdict", ""),
        p.get("contestId"),
        p.get("index"),
        s["author"].get("participantType", ""),
        s.get("passedTestCount", 0),
    ]


def collect_user(handle):
    path = USERS_DIR / f"{handle}.json.gz"

    if path.exists():
        return

    rating = call("user.rating", handle=handle)
    submissions = call("user.status", handle=handle)
    user = {
        "handle": handle,
        "rating": [short_rating(r) for r in rating],
        "subs": [short_submission(s) for s in submissions if "contestId" in s["problem"]],
    }

    unfinished_path = path.with_suffix(".tmp")
    with gzip.open(unfinished_path, "wt", encoding="utf-8") as f:
        json.dump(user, f)
    unfinished_path.replace(path)
