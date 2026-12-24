import numpy as np
from common import DAY


HARD_GAP = 100


def share(part, total):
    return part / total if total else np.nan


def is_upsolved(submission, contest_times):
    contest_time = contest_times.get(submission.contest)
    return (submission.kind == "PRACTICE"
            and contest_time is not None
            and contest_time < submission.time)


def describe_practice(solved, submissions, rating, contest_times, problems):
    difficulties = []
    tags = set()
    days = set()
    upsolved = 0

    for s in solved:
        problem = problems.get(f"{s.contest}{s.index}", {})

        if problem.get("rating"):
            difficulties.append(problem["rating"])

        tags.update(problem.get("tags", []))
        days.add(s.time // DAY)

        if is_upsolved(s, contest_times):
            upsolved += 1

    gaps = [d - rating for d in difficulties]
    hard = [gap for gap in gaps if gap >= HARD_GAP]
    failed = [s for s in submissions if s.verdict != "OK"]

    return {
        "solved_count": len(solved),
        "active_days": len(days),
        "difficulty_gap": np.mean(gaps) if gaps else np.nan,
        "hard_share": share(len(hard), len(gaps)),
        "tag_count": len(tags),
        "upsolve_share": share(upsolved, len(solved)),
        "fail_share": share(len(failed), len(submissions)),
    }
