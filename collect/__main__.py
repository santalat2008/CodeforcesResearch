import argparse
import time
from pathlib import Path

from collect.lists import download_problems, rated_list
from collect.sampling import sample
from collect.users import collect_user
from common import USERS_DIR


def main():
    parser = argparse.ArgumentParser(prog="python -m collect")
    parser.add_argument("--users", type=int, default=300, help="tasodifiy tanlanadigan odamlar soni")
    parser.add_argument("--handles-file", help="odamlar ro'yxati yozilgan fayl (har qatorda bitta handle)")
    args = parser.parse_args()

    USERS_DIR.mkdir(parents=True, exist_ok=True)
    download_problems()

    if args.handles_file:
        handles = Path(args.handles_file).read_text().split()
    else:
        handles = sample(rated_list(), args.users)

    failed = 0
    start = time.time()
    for i, handle in enumerate(handles, 1):
        try:
            collect_user(handle)
        except LookupError:
            print("  akkaunt topilmadi:", handle)
        except RuntimeError as e:
            failed += 1
            print("  yuklab bo'lmadi:", handle, e)
        if i % 25 == 0:
            minutes = (time.time() - start) / 60
            print(f"{i}/{len(handles)}  ({minutes:.1f} daqiqa)", flush=True)

    total = len(list(USERS_DIR.glob("*.json.gz")))
    print(f"Tugadi. data/users ichida jami {total} ta odam bor.")
    if failed:
        print(f"{failed} ta odam yuklanmadi. Shu buyruqni qayta ishga tushiring.")


if __name__ == "__main__":
    main()
