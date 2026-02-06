import re
from osint.utils.formatting import print_header, print_kv

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def lookup_email(address: str):
    print_header("Email Lookup")

    is_valid = bool(EMAIL_REGEX.match(address))
    print_kv("Valid format", is_valid)

    local, _, domain = address.partition("@")
    print_kv("Local part", local)
    print_kv("Domain", domain)

    # Placeholder for future integrations (e.g., DNS, breach APIs)
    print_kv("Notes", "Add DNS / breach checks here later.")