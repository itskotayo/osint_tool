def print_header(title: str):
    print("\n" + "=" * 50)
    print(title.upper())
    print("=" * 50)

def print_kv(key: str, value: str):
    print(f"{key:15}: {value}")