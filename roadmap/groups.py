from collections import defaultdict

from common import DAY, USERS_DIR, load_user
from roadmap.phases import find_phases


def first_solve_times(submissions):
    times = {}
    for s in submissions:
        key = f"{s.contest}{s.index}"
        if s.verdict == "OK" and key not in times:
            times[key] = s.time
    return times


def describe_phase(handle, contests, solve_times, start, end):
    first_day = max(start, contests[0].time)
    return {
        "handle": handle,
        "end": end,
        "days": (end - first_day) / DAY,
        "contests": len([c for c in contests if start < c.time <= end]),
        "solved": [key for key, time in solve_times.items() if start <= time < end],
    }


def drop_unfinished(group, last_activity):
    return [user for user in group if user["end"] <= last_activity]


def build_groups():
    climbers = defaultdict(list)
    stuck = defaultdict(list)
    last_activity = 0

    for path in sorted(USERS_DIR.glob("*.json.gz")):
        handle, contests, submissions = load_user(path)
        for event in contests[-1:] + submissions[-1:]:
            last_activity = max(last_activity, event.time)

        climbed_phases, stuck_phases = find_phases(contests)
        solve_times = first_solve_times(submissions)
        for rank, (start, end) in climbed_phases.items():
            climbers[rank].append(describe_phase(handle, contests, solve_times, start, end))
        for rank, (start, end) in stuck_phases.items():
            stuck[rank].append(describe_phase(handle, contests, solve_times, start, end))

    for rank in stuck:
        stuck[rank] = drop_unfinished(stuck[rank], last_activity)
    return climbers, stuck


def count_users(climbers, stuck):
    handles = set()
    for groups in (climbers, stuck):
        for group in groups.values():
            handles.update(user["handle"] for user in group)
    return len(handles)
