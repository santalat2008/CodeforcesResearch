import numpy as np
import pandas as pd


FEATURES = ["solved_count", "active_days", "difficulty_gap", "hard_share",
            "tag_count", "upsolve_share", "fail_share"]
MIN_SOLVED = 5


def feature_effects(matrix, growth):
    constant, *effects = np.linalg.lstsq(matrix, growth, rcond=None)[0]
    return effects[:len(FEATURES)]


def make_matrix(windows, with_previous):
    values = windows[FEATURES]
    scaled = (values - values.mean()) / values.std()
    bands = pd.get_dummies(windows.band, prefix="b", drop_first=True, dtype=float)
    controls = ["next_contests"]

    if with_previous:
        controls.append("previous_growth")

    table = pd.concat([scaled, bands, windows[controls]], axis=1)
    table.insert(0, "const", 1.0)

    return table.to_numpy(float)


def effects_on_random_users(matrix, growth, handles, repeats):
    users = pd.unique(handles)
    rows_of = {u: np.where(handles == u)[0] for u in users}
    random = np.random.default_rng(0)
    results = []

    for _ in range(repeats):
        random_users = random.choice(users, len(users))
        rows = np.concatenate([rows_of[u] for u in random_users])
        results.append(feature_effects(matrix[rows], growth[rows]))

    return np.array(results)


def regression(df, with_previous=True, repeats=300):
    windows = df[df.solved_count >= MIN_SOLVED].dropna(subset=FEATURES)
    matrix = make_matrix(windows, with_previous)
    growth = windows.growth.to_numpy(float)
    random_effects = effects_on_random_users(matrix, growth, windows.handle.to_numpy(), repeats)

    return pd.DataFrame(
        {
            "coef": feature_effects(matrix, growth),
            "lo": np.percentile(random_effects, 2.5, axis=0),
            "hi": np.percentile(random_effects, 97.5, axis=0),
            "n_windows": len(windows),
        },
        index=FEATURES
    )
