from collect.lists import rated_list
from collect.sampling import sample
from common import USERS_DIR, load_user


SAMPLE_USERS = 3000


def read_sample_users():
    sample_handles = set(sample(rated_list(), SAMPLE_USERS))

    for path in USERS_DIR.glob("*.json.gz"):

        handle = path.name.removesuffix(".json.gz")

        if handle in sample_handles:
            yield load_user(path)
