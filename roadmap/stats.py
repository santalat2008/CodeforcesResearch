import re
from collections import Counter

import numpy as np

from roadmap.phases import RANKS

TOP_TAGS = 12
TOP_PROBLEMS = 300
PROBLEM_KEY = re.compile(r"^(\d+)([A-Z]\d*)$")


def percentile(values, p):
    if not values:
        return None
    return float(np.percentile(values, p))


def ratings_by_user(group, problems):
    result = []
    for user in group:
        ratings = []
        for key in user["solved"]:
            rating = problems.get(key, {}).get("rating")
            if rating:
                ratings.append(rating)
        if ratings:
            result.append(ratings)
    return result


def rating_shares(ratings):
    shares = Counter()
    for user_ratings in ratings:
        for r in user_ratings:
            shares[r // 100 * 100] += 1 / len(user_ratings)
    return {r: shares[r] / len(ratings) for r in sorted(shares)}


def tag_shares(group, problems):
    shares = Counter()
    users = 0
    for user in group:
        tags = []
        for key in user["solved"]:
            tags += problems.get(key, {}).get("tags", [])
        if not tags:
            continue
        users += 1
        for tag, count in Counter(tags).items():
            shares[tag] += count / len(tags)
    return {tag: share / users for tag, share in shares.items()}


def most_common_first(item):
    name, share = item
    return -share, name


def top_tags(climbers, stuck, problems):
    climber_shares = tag_shares(climbers, problems)
    stuck_shares = tag_shares(stuck, problems)
    rows = []
    for tag, share in sorted(climber_shares.items(), key=most_common_first)[:TOP_TAGS]:
        lift = None
        if stuck_shares.get(tag):
            lift = round(share / stuck_shares[tag], 2)
        rows.append({"tag": tag, "share": round(share, 4), "lift": lift})
    return rows


def top_problems(climbers, problems):
    counts = Counter()
    for user in climbers:
        counts.update(user["solved"])
    shares = {key: count / len(climbers) for key, count in counts.items()}

    rows = []
    for key, share in sorted(shares.items(), key=most_common_first)[:TOP_PROBLEMS]:
        match = PROBLEM_KEY.match(key)
        if not match:
            continue
        contest, index = match.groups()
        problem = problems.get(key, {})
        rows.append({
            "key": key,
            "url": f"https://codeforces.com/problemset/problem/{contest}/{index}",
            "share": round(share, 4),
            "rating": problem.get("rating"),
            "tags": problem.get("tags", []),
        })
    return rows


def user_medians(climbers, problems):
    return [float(np.median(r)) for r in ratings_by_user(climbers, problems)]


def transition(rank, climbers, stuck, problems):
    ratings = ratings_by_user(climbers, problems)
    medians = user_medians(climbers, problems)
    hard_quarter = [float(np.percentile(r, 75)) for r in ratings]
    days = [u["days"] for u in climbers]
    contests = [u["contests"] for u in climbers]
    solved = [len(u["solved"]) for u in climbers]
    stuck_solved = [len(u["solved"]) for u in stuck]

    from_min, from_name = RANKS[rank]
    to_min, to_name = RANKS[rank + 1]
    return {
        "from": from_name,
        "to": to_name,
        "from_min": from_min,
        "to_min": to_min,
        "climbers": len(climbers),
        "stuck": len(stuck),
        "median_days": percentile(days, 50),
        "median_contests": percentile(contests, 50),
        "solved_median": percentile(solved, 50),
        "solved_q25": percentile(solved, 25),
        "solved_q75": percentile(solved, 75),
        "stuck_solved_median": percentile(stuck_solved, 50),
        "difficulty_median": percentile(medians, 50),
        "difficulty_q25": percentile(medians, 25),
        "difficulty_q75": percentile(medians, 75),
        "challenge_median": percentile(hard_quarter, 50),
        "rating_bins": rating_shares(ratings),
        "tags": top_tags(climbers, stuck, problems),
        "problems": top_problems(climbers, problems),
    }
