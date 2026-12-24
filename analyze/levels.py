import pandas as pd


MIN_SOLVED = 10

LEVELS = [0, 1600, 2100, 5000]
LEVEL_NAMES = ["1600 dan past", "1600-2099", "2100 va undan yuqori"]

GAPS = [-5000, -300, 0, 300, 5000]
GAP_NAMES = ["300+ ball oson", "0-300 ball oson", "0-300 ball qiyin", "300+ ball qiyin"]


def growth_by_level(df):

    active = df[df.solved_count >= MIN_SOLVED].dropna(subset=["difficulty_gap"])
    level = pd.cut(active.rating, LEVELS, labels=LEVEL_NAMES, right=False).rename("level")
    gap = pd.cut(active.difficulty_gap, GAPS, labels=GAP_NAMES).rename("difficulty")
    groups = active.groupby([level, gap], observed=False).extra_growth

    return groups.agg(windows="count", extra_growth="mean").round(1).reset_index()


def as_table(levels):
    return levels.pivot(index="level", columns="difficulty", values="extra_growth")
