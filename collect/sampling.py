import random


def sample(users, n, seed=42):

    bands = {}
    for u in users:

        rating = min(max(u["rating"], 800), 2800)
        band = rating // 200 * 200
        bands.setdefault(band, []).append(u["handle"])

    rnd = random.Random(seed)
    for handles in bands.values():
        rnd.shuffle(handles)

    result = []
    longest = max((len(handles) for handles in bands.values()), default=0)
    for i in range(longest):

        if len(result) >= n:
            break

        for band in sorted(bands):
            if i < len(bands[band]):
                result.append(bands[band][i])

    return result[:n]
