import random
from datetime import datetime, timezone

NEW_RATING_SYSTEM = datetime(2020, 6, 1, tzinfo=timezone.utc).timestamp()
TOP_RATING = 2600
RATING_BANDS = [(1200, 1400), (1400, 1600), (1600, 1900), (1900, 2100)]
USERS_PER_BAND = 325


def select_top(users, collected):
    return [u["handle"] for u in users
            if u["max_rating"] >= TOP_RATING and u["handle"] not in collected]


def select_low(users, collected, seed=7):
    new_users = [u for u in users
                 if u["registered"] >= NEW_RATING_SYSTEM and u["handle"] not in collected]
    rnd = random.Random(seed)
    result = []
    for low, high in RATING_BANDS:
        handles = [u["handle"] for u in new_users if low <= u["max_rating"] < high]
        rnd.shuffle(handles)
        result += handles[:USERS_PER_BAND]
    return result
