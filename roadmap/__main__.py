import json

from common import OUT, load_problems, stop_if_no_data
from roadmap.groups import build_groups, count_users
from roadmap.phases import RANKS
from roadmap.report import plot_difficulty, write_report
from roadmap.stats import transition, user_medians

MIN_CLIMBERS = 30


def main():
    stop_if_no_data()
    OUT.mkdir(exist_ok=True)
    problems = load_problems()
    climbers, stuck = build_groups()
    users = count_users(climbers, stuck)

    transitions = []
    medians = []
    for rank in range(len(RANKS) - 1):
        if len(climbers[rank]) < MIN_CLIMBERS:
            continue
        t = transition(rank, climbers[rank], stuck[rank], problems)
        transitions.append(t)
        medians.append(user_medians(climbers[rank], problems))
        print(f"{t['from']} -> {t['to']}: {t['climbers']} kishi, "
              f"{t['median_days']:.0f} kun, {t['solved_median']:.0f} ta masala")

    if not transitions:
        raise SystemExit(f"Ma'lumot kam: birorta darajadan {MIN_CLIMBERS} kishi ko'tarilmagan. Ko'proq odam yig'ing.")

    result = {"users": users, "transitions": transitions}
    (OUT / "roadmap.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
    write_report(users, transitions)
    plot_difficulty(transitions, medians)


if __name__ == "__main__":
    main()
