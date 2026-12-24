import pandas as pd

from analyze.data import read_sample_users
from analyze.practice import describe_practice
from common import DAY, load_problems


PRACTICE_PERIOD = 60 * DAY
OUTCOME_PERIOD = 90 * DAY
UNRELIABLE_FIRST_CONTESTS = 6
MIN_NEXT_CONTESTS = 2


def first_solutions(submissions):
    solved = {}

    for s in submissions:
        key = (s.contest, s.index)

        if s.verdict == "OK" and key not in solved:
            solved[key] = s

    return list(solved.values())


def in_period(items, start, end):
    return [item for item in items if start <= item.time < end]


def contests_in_next_90_days(contests, i):
    return [c for c in contests[i + 1:] if c.time <= contests[i].time + OUTCOME_PERIOD]


def choose_starts(contests):
    starts = []
    previous_window_end = 0

    for i in range(UNRELIABLE_FIRST_CONTESTS, len(contests)):
        time = contests[i].time

        if time < previous_window_end:
            continue

        if len(contests_in_next_90_days(contests, i)) >= MIN_NEXT_CONTESTS:
            starts.append(i)
            previous_window_end = time + OUTCOME_PERIOD

    return starts


def rating_90_days_ago(contests, i):
    earlier = [c for c in contests[:i] if c.time <= contests[i].time - OUTCOME_PERIOD]
    return earlier[-1].new_rating if earlier else contests[0].new_rating


def user_windows(handle, contests, submissions, problems):
    contest_times = {c.id: c.time for c in contests}
    solved_in_practice = [s for s in first_solutions(submissions) if s.kind != "CONTESTANT"]

    windows = []

    for i in choose_starts(contests):
        time = contests[i].time
        rating = contests[i].new_rating
        future = contests_in_next_90_days(contests, i)

        window = {
            "handle": handle,
            "time": time,
            "rating": rating,
            "growth": future[-1].new_rating - rating,
            "next_contests": len(future),
            "previous_growth": rating - rating_90_days_ago(contests, i),
        }

        window.update(describe_practice(
            in_period(solved_in_practice, time - PRACTICE_PERIOD, time),
            in_period(submissions, time - PRACTICE_PERIOD, time),
            rating, contest_times, problems,
        ))
        windows.append(window)

    return windows


def drop_unfinished_windows(df, last_activity):
    return df[df.time + OUTCOME_PERIOD <= last_activity].copy()


def add_extra_growth(df):
    df["band"] = df.rating.clip(800, 2799) // 200 * 200
    df["extra_growth"] = df.growth - df.groupby("band").growth.transform("mean")
    return df


def build_table():
    problems = load_problems()
    rows = []
    last_activity = 0

    for handle, contests, submissions in read_sample_users():
        rows += user_windows(handle, contests, submissions, problems)

        for event in contests[-1:] + submissions[-1:]:
            last_activity = max(last_activity, event.time)

    if not rows:
        raise SystemExit("Birorta ham davr topilmadi. Ko'proq odam yig'ing: python -m collect --users 3000")

    df = drop_unfinished_windows(pd.DataFrame(rows), last_activity)

    return add_extra_growth(df)
