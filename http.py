import requests


class HttpClient:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def get_json(self, url: str, params: dict | None = None) -> dict:
        try:
            resp = requests.get(url, params=params, timeout=self.timeout)
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            return {"error": str(e)}