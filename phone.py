import requests
from osint.utils.formatting import print_header, print_kv

API_KEY = "YOUR_NUMVERIFY_KEY"

def lookup_phone(number: str):
    print_header("Phone Lookup")

    url = f"http://apilayer.net/api/validate?access_key={API_KEY}&number={number}&format=1"
    r = requests.get(url).json()

    if "valid" not in r:
        print("Error: Invalid API response")
        return

    print_kv("Valid", r["valid"])
    print_kv("Number", r["international_format"])
    print_kv("Country", r["country_name"])
    print_kv("Location", r["location"])
    print_kv("Carrier", r["carrier"])
    print_kv("Line Type", r["line_type"])