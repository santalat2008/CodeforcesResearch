import json

from collect.api import call
from common import DATA, USERS_DIR, stop_if_no_data
from make_targets.select import select_low, select_top


def load_users():
    path = DATA / "rated_list_v2.json"
    if not path.exists():
        print("Hamma foydalanuvchilar ro'yxati yuklanmoqda, biroz kuting...")
        users = []
        for u in call("user.ratedList", activeOnly="false", includeRetired="true"):
            users.append({
                "handle": u["handle"],
                "rating": u.get("rating", 0),
                "max_rating": u.get("maxRating", 0),
                "registered": u.get("registrationTimeSeconds", 0),
            })
        path.write_text(json.dumps(users))
    return json.loads(path.read_text())


def main():
    stop_if_no_data()
    path = DATA / "targets_v2.txt"
    if path.exists():
        raise SystemExit(f"{path.name} allaqachon bor. Yangisini tuzish uchun avval uni o'chiring.")

    users = load_users()
    collected = {p.name.removesuffix(".json.gz") for p in USERS_DIR.glob("*.json.gz")}

    top = select_top(users, collected)
    low = select_low(users, collected)
    targets = top + low
    path.write_text("\n".join(targets))
    print(f"Yuqori reytingli: {len(top)}, past va o'rta reytingli: {len(low)}, jami: {len(targets)}")


if __name__ == "__main__":
    main()
