import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

from common import OUT


matplotlib.use("Agg")


NAMES = {
    "solved_count": "Yechilgan masalalar soni",
    "active_days": "Masala yechilgan kunlar soni",
    "difficulty_gap": "Masalalar o'z reytingidan qancha qiyin",
    "hard_share": "Qiyin masalalar ulushi (o'z reytingidan 100+ yuqori)",
    "tag_count": "Har xil mavzular soni",
    "upsolve_share": "Contestdan keyin yechilganlar ulushi (upsolving)",
    "fail_share": "Noto'g'ri yechimlar ulushi",
}


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=130)


def plot_baseline(df):
    g = df.groupby("band").growth.agg(["mean", "sem", "count"])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(g.index.astype(str), g["mean"], yerr=1.96 * g["sem"], color="#72B7B2", capsize=4)
    ax.axhline(0, color="#555", lw=0.8)
    ax.set_title("Keyingi 90 kunda reyting o'rtacha qancha o'zgargan")
    ax.set_xlabel("Boshlang'ich reyting (200 ballik oraliqlar)")
    ax.set_ylabel("Reyting o'zgarishi, ball")

    save(fig, "1_baseline_by_band.png")


def plot_groups(ax, df, column, bins, labels, title, xlabel):
    d = df.dropna(subset=[column]).copy()
    d["bin"] = pd.cut(d[column], bins=bins, labels=labels, include_lowest=True)
    g = d.groupby("bin", observed=False).extra_growth.agg(["mean", "sem", "count"])
    g = g[g["count"] >= 15]

    ax.bar(range(len(g)), g["mean"], yerr=1.96 * g["sem"], color="#4C78A8", capsize=4)
    ax.axhline(0, color="#555", lw=0.8)
    ax.set_xticks(range(len(g)), g.index.astype(str), rotation=0)
    ax.set_title(title, fontsize=11)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Qo'shimcha o'sish, ball")

    for i, n in enumerate(g["count"]):
        ax.text(i, ax.get_ylim()[0], f"n={n}", ha="center", va="bottom", fontsize=7, color="#666")


def plot_practice(df):
    active = df[df.solved_count >= 10]
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    plot_groups(
        axes[0, 0], df, "solved_count",
        [-0.1, 0, 5, 15, 30, 60, 1e9],
        ["0", "1-5", "6-15", "16-30", "31-60", "61+"],
        "60 kunda nechta masala yechgan", "Yechilgan masalalar soni"
    )

    plot_groups(
        axes[0, 1], active, "difficulty_gap",
        [-3000, -300, -150, 0, 150, 300, 3000],
        ["<-300", "-300..-150", "-150..0", "0..150", "150..300", ">300"],
        "Qanchalik qiyin masalalar yechgan (kamida 10 ta yechganlar)", "Masalalarning o'rtacha reytingi - o'z reytingi"
    )

    plot_groups(
        axes[1, 0], df, "active_days",
        [-0.1, 0, 5, 15, 30, 61],
        ["0", "1-5", "6-15", "16-30", "31-60"],
        "60 kunning nechtasida masala yechgan", "Masala yechilgan kunlar soni"
    )

    plot_groups(
        axes[1, 1], active, "upsolve_share",
        [-0.01, 0.0001, 0.2, 0.4, 1.0],
        ["0%", "1-20%", "20-40%", "40%+"],
        "Contest masalalarini keyin yechish (kamida 10 ta yechganlar)", "Contestdan keyin yechilgan masalalar ulushi"
    )

    fig.suptitle("60 kunlik mashq va keyingi 90 kundagi qo'shimcha o'sish\n"
                 "(0 - reytingi yaqin odamlarning o'rtachasi, tik chiziqlar - 95% ishonch oralig'i)", fontsize=13)

    save(fig, "2_practice_vs_growth.png")


def plot_regression(reg):
    reg = reg.sort_values("coef")
    y = range(len(reg))
    fig, ax = plt.subplots(figsize=(11, 5))

    ax.errorbar(reg.coef, y, xerr=[reg.coef - reg.lo, reg.hi - reg.coef],
                fmt="o", color="#E45756", capsize=4)

    ax.axvline(0, color="#555", lw=0.8)

    ax.set_yticks(list(y), [NAMES[name] for name in reg.index])

    ax.set_xlabel("Ko'rsatkich 1 standart og'ishga katta bo'lganda o'sish farqi, ball\n"
                  "(qolganlari bir xil bo'lganda)")

    n = reg.n_windows.iloc[0]
    ax.set_title("Mashq ko'rsatkichlari va reyting o'sishi\n"
                 "(reyting, contestlar soni va oldingi o'sish hisobga olingan, "
                 f"{n} ta davr)", fontsize=10)

    save(fig, "3_regression.png")
