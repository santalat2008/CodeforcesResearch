import json

from analyze.levels import as_table, growth_by_level
from analyze.plots import plot_baseline, plot_practice, plot_regression
from analyze.regression import regression
from analyze.windows import build_table
from common import OUT, stop_if_no_data


def main():
    stop_if_no_data()
    OUT.mkdir(exist_ok=True)

    windows = build_table()
    windows.to_csv(OUT / "windows.csv", index=False)
    users = windows.handle.nunique()
    print(f"Foydalanuvchilar: {users}, davrlar: {len(windows)}")

    plot_baseline(windows)
    plot_practice(windows)
    levels = growth_by_level(windows)
    levels.to_csv(OUT / "difficulty_by_level.csv", index=False)
    print("\nReyting va masala qiyinligi bo'yicha qo'shimcha o'sish (ball):")
    print(as_table(levels).to_string())

    plain = regression(windows, with_previous=False)
    full = regression(windows)
    plain.to_csv(OUT / "regression_no_momentum.csv")
    full.to_csv(OUT / "regression.csv")
    plot_regression(full)
    print("\nHar bir ko'rsatkichning o'sish bilan bog'liqligi (ball):")
    print(full.round(1).to_string())

    summary = {
        "users": users,
        "windows": len(windows),
        "regression": full.round(2).to_dict(orient="index"),
        "regression_no_momentum": plain.round(2).to_dict(orient="index"),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
