import httpx
class WorldBankClient:
    BASE_URL = "https://api.worldbank.org/v2/country/MAR/indicator"
    def fetch_indicator(self, indicator_id):
        try:
            response = httpx.get(
                f"{self.BASE_URL}/{indicator_id}",
                params={"format": "json", "per_page": 100}, timeout=5
            )
            response.raise_for_status()
            response_json = response.json()
            metadata = response_json[0]
            data = response_json[1]
            return metadata, data
        except httpx.HTTPStatusError as e:
            print(f"Error fetching data: {e}")
        except httpx.RequestError as e:
            print(f"Request error: {e}")
    def fetch_all_pages(self, indicator_id):
        all_data = []
        page = 1
        while True:
            try:
                response = httpx.get(
                    f"{self.BASE_URL}/{indicator_id}",
                    params={"format": "json", "per_page": 100, "page": page}, timeout=5
                )
                response.raise_for_status()
                response_json = response.json()
                metadata = response_json[0]
                data = response_json[1]
                if not data:
                    break
                all_data.extend(data)
                if page >= metadata["pages"]:
                    break
                page += 1
            except httpx.HTTPStatusError as e:
                print(f"Error fetching data: {e}")
                break
            except httpx.RequestError as e:
                raise 
        return all_data