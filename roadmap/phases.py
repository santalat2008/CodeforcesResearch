from common import DAY


RANKS = [
    (0, "Newbie"),
    (1200, "Pupil"),
    (1400, "Specialist"),
    (1600, "Expert"),
    (1900, "Candidate Master"),
    (2100, "Master"),
    (2300, "International Master"),
    (2400, "Grandmaster"),
    (2600, "International Grandmaster"),
    (3000, "Legendary Grandmaster"),
]
UNRELIABLE_FIRST_CONTESTS = 5
STUCK_DAYS = 365
STUCK_MIN_CONTESTS = 3


def rank_of(rating):
    rank = 0
    for i, (minimum, _) in enumerate(RANKS):
        if rating >= minimum:
            rank = i
    return rank


def find_phases(contests):
    climbed, stuck = {}, {}
    if len(contests) <= UNRELIABLE_FIRST_CONTESTS + 1:
        return climbed, stuck

    reliable = contests[UNRELIABLE_FIRST_CONTESTS:]
    times = [c.time for c in reliable]
    ranks = [rank_of(c.new_rating) for c in reliable]

    for rank in range(len(RANKS) - 1):

        if rank not in ranks:
            continue
        i = ranks.index(rank)
        fell_from_higher_rank = max(ranks[:i], default=0) > rank

        if fell_from_higher_rank:
            continue

        started_as_newbie = rank == 0 and i == 0
        start = 0 if started_as_newbie else times[i]

        higher = [j for j in range(i, len(ranks)) if ranks[j] > rank]
        if higher:
            climbed[rank] = (start, times[higher[0]])
        else:
            end = max(start, contests[0].time) + STUCK_DAYS * DAY
            contests_in_phase = [c for c in contests if start < c.time <= end]
            if len(contests_in_phase) >= STUCK_MIN_CONTESTS:
                stuck[rank] = (start, end)

    return climbed, stuck
