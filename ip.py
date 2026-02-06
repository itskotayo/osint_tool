from osint.utils.http import HttpClient
from osint.utils.formatting import print_header, print_kv


def lookup_ip(address: str):
    print_header("IP Lookup")

    client = HttpClient()
    # Using ip-api.com (no key, basic info)
    url = f"http://ip-api.com/json/{address}"
    data = client.get_json(url)

    if data.get("status") != "success":
        print_kv("Error", data.get("message", "Lookup failed"))
        return

    print_kv("IP", data.get("query"))
    print_kv("Country", data.get("country"))
    print_kv("Region", data.get("regionName"))
    print_kv("City", data.get("city"))
    print_kv("ISP", data.get("isp"))
    print_kv("Org", data.get("org"))
    print_kv("AS", data.get("as"))
    print_kv("Lat", data.get("lat"))
    print_kv("Lon", data.get("lon"))