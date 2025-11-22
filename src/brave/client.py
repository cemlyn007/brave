import httpx

from brave.models import WebSearchApiResponse, WebSearchParams

BASE_URL = "https://api.search.brave.com/res/v1/web/search"


class Brave:
    def __init__(self, api_key: str, base_url: str | None = None) -> None:
        self.api_key = api_key
        self.base_url = base_url or BASE_URL
        self.headers = {
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "x-subscription-token": self.api_key,
        }

    async def search_web(self, params: WebSearchParams) -> WebSearchApiResponse:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                self.base_url,
                headers=self.headers,
                params=params.model_dump(exclude_none=True),
            )
        response.raise_for_status()
        return WebSearchApiResponse.model_validate_json(response.content, strict=True)
