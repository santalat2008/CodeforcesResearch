import matplotlib
import matplotlib.pyplot as plt

from common import OUT

matplotlib.use("Agg")


def transition_text(t):
    stuck_solved = "ma'lumot yo'q"
    if t["stuck_solved_median"] is not None:
        stuck_solved = f"{t['stuck_solved_median']:.0f}"
    lines = [
        f"\n## {t['from']} → {t['to']}\n",
        f"- Ko'tarilganlar: {t['climbers']} kishi, qotib qolganlar: {t['stuck']} kishi",
        f"- Ko'tarilish uchun ketgan vaqt: **{t['median_days']:.0f} kun**, {t['median_contests']:.0f} ta contest",
        f"- Shu vaqtda yechilgan masalalar: **{t['solved_median']:.0f}** "
        f"(ko'pchilikda {t['solved_q25']:.0f}–{t['solved_q75']:.0f})",
        f"- Qotib qolganlar bir yilda yechgan masalalar: {stuck_solved}",
        f"- Ko'tarilganlar yechgan masalalar reytingi: **{t['difficulty_median']:.0f}** "
        f"(ko'pchilikda {t['difficulty_q25']:.0f}–{t['difficulty_q75']:.0f}), "
        f"eng qiyin choragi **{t['challenge_median']:.0f}** dan boshlanadi",
    ]

    lines += ["\n| Mavzu | Ko'tarilganlarda ulushi | Qotib qolganlarga nisbatan |", "|---|---|---|"]
    for tag in t["tags"][:8]:
        lift = f"{tag['lift']}×" if tag["lift"] else "-"
        lines.append(f"| {tag['tag']} | {tag['share']:.1%} | {lift} |")

    lines += ["\n| Masala | Reytingi | Ko'tarilganlarning necha foizi yechgan |", "|---|---|---|"]
    for p in t["problems"][:10]:
        lines.append(f"| [{p['key']}]({p['url']}) | {p['rating'] or '-'} | {p['share']:.0%} |")
    return lines


def write_report(users, transitions):
    lines = [
        "# Keyingi darajaga chiqqanlar qancha va qanday masala yechgan?\n",
        f"Tahlilga kirgan odamlar: {users}.\n",
        "- **Ko'tarilganlar** — keyingi darajaga chiqqanlar.",
        "- **Qotib qolganlar** — shu darajaga yetib, keyingisiga chiqa olmaganlar.",
        "- Qalin raqamlar — mediana: odamlarning yarmida bundan kam, yarmida ko'p.",
        "- \"Ko'pchilikda\" — odamlarning o'rtadagi 50 foizi.",
        "- \"Qotib qolganlarga nisbatan\" — 1 dan katta bo'lsa, bu mavzu ko'tarilganlarda ko'proq uchraydi, "
        "kichik bo'lsa, kamroq.\n",
        "Bu ko'tarilganlar nima qilganini ko'rsatadi. Xuddi shunday qilish ko'tarilishni kafolatlamaydi.",
    ]
    for t in transitions:
        lines += transition_text(t)
    (OUT / "ROADMAP.md").write_text("\n".join(lines), encoding="utf-8")


def short_label(t):
    label = f"{t['from']}\n→ {t['to']}"
    label = label.replace("International ", "Int. ")
    label = label.replace("Candidate ", "Cand. ")
    label = label.replace("Legendary ", "Leg. ")
    return label.replace("Grandmaster", "GM")


def plot_difficulty(transitions, medians):
    labels = [short_label(t) for t in transitions]
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.boxplot(medians, showfliers=False)
    ax.set_xticks(range(1, len(labels) + 1), labels, fontsize=8)
    ax.set_ylabel("Yechilgan masalalar reytingi")
    ax.set_title("Keyingi darajaga chiqqanlar qanday qiyinlikdagi masalalar yechgan\n"
                 "(quti - odamlarning o'rtadagi 50 foizi, qizil chiziq - keyingi daraja chegarasi)", fontsize=11)
    for i, t in enumerate(transitions, 1):
        ax.hlines(t["to_min"], i - 0.4, i + 0.4, colors="#E45756", linestyles="--", lw=1)
    fig.tight_layout()
    fig.savefig(OUT / "4_roadmap_difficulty.png", dpi=130)
