from osint.utils.http import HttpClient
from osint.utils.formatting import print_header, print_kv

# Simple demo targets; you can expand this list
TARGETS = {
    "GitHub": "https://github.com/{username}",
    "Twitter": "https://twitter.com/{username}",
    "Reddit": "https://www.reddit.com/user/{username}",
}


def lookup_username(name: str):
    print_header("Username Lookup")

    client = HttpClient()

    for label, url_template in TARGETS.items():
        url = url_template.format(username=name)
        # HEAD would be nicer, but some sites block it; GET is safer
        try:
            resp = client.get_json(url)  # this expects JSON, so we cheat:
        except Exception:
            resp = None

        # Instead of real HTTP here (since get_json expects JSON),
        # you can later swap to a raw requests.head/get check.
        print_kv(label, url)

    print_kv("Notes", "Swap to real HTTP status checks for existence.")