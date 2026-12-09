import requests

class MetaAPI:
    BASE = "https://graph.facebook.com"
    def __init__(self, token, version="v27.0"):
        self.token = token
        self.version = version
        self.base = f"{self.BASE}/{version}"

    def request(self, method, path, **kwargs):
        params = kwargs.pop("params", {})
        data = kwargs.pop("data", {})
        params["access_token"] = self.token
        url = f"{self.base}/{path.lstrip('/')}"
        response = requests.request(method, url, params=params if method == "GET" else None,
                                    data={**data, "access_token": self.token} if method != "GET" else None,
                                    timeout=30, **kwargs)
        try: payload = response.json()
        except ValueError: response.raise_for_status(); raise RuntimeError("Meta returned a non-JSON response")
        if not response.ok or "error" in payload:
            err = payload.get("error", {})
            raise RuntimeError(f"Meta API {err.get('code','')}: {err.get('message', response.text)}")
        return payload

    def my_pages(self):
        return self.request("GET", "me/accounts", params={"fields":"id,name,access_token,tasks","limit":100}).get("data", [])

    def page_overview(self, page_id):
        return self.request("GET", page_id, params={"fields":"id,name,fan_count,followers_count,link"})

    def publish(self, page_id, message):
        return self.request("POST", f"{page_id}/feed", data={"message":message})
