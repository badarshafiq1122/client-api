"""API Client for JSONPlaceholder API"""
import httpx

from schema import APIResponse


class APIClient:
    """Async client."""

    def __init__(self, base_url: str, timeout: int = 5) -> None:
        self.base_url = base_url
        self._client = httpx.AsyncClient(timeout=timeout)

    async def close(self) -> None:
        """Close the underlying HTTP client."""
        await self._client.aclose()

    async def _request(
        self,
        method: str,
        endpoint: str,
    ) -> APIResponse:
        """API request maker."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        try:
            return await self._do_request(method, url)
        except httpx.HTTPStatusError as err:
            return APIResponse(success=False, status_code=err.response.status_code,
                               error=str(err))
        except httpx.RequestError as err:
            return APIResponse(success=False, status_code=0, error=str(err))
        except Exception as err:
            return APIResponse(success=False, status_code=0, error=f"Client error: {err}")

    async def _do_request(
        self,
        method: str,
        url: str
    ) -> APIResponse:
        """Perform HTTP request and wrap response."""
        response = await self._client.request(
            method=method,
            url=url
        )
        response.raise_for_status()
        await self.close()
        return APIResponse(
            success=True,
            status_code=response.status_code,
            payload=response.json(),
            error=None,
        )


class JSONPlaceholderClient(APIClient):
    """JSONPlaceholder API Async Client."""

    def __init__(self, timeout: int = 5) -> None:
        super().__init__("https://jsonplaceholder.typicode.com", timeout=timeout)

    async def todo(self, todo_id: int) -> APIResponse:
        """Get todo by ID."""
        endpoint = f"todos/{todo_id}"
        return await self._request("GET", endpoint)

    async def comments(self, post_id: int) -> APIResponse:
        """Get comments for post."""
        endpoint = f"posts/{post_id}/comments"
        return await self._request("GET", endpoint)

    async def albums(self, user_id: int) -> APIResponse:
        """Get albums of a user."""
        endpoint = f"users/{user_id}/albums"
        return await self._request("GET", endpoint)
