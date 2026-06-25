import asyncio

import httpx


class RepeatClient:
    def __init__(self, base_url: str = "http://localhost:8000", timeout: float = 5.0):
        self.base_url = base_url
        self.timeout = timeout
        self._client = httpx.Client(timeout=timeout)

    def __enter__(self) -> "RepeatClient":
        return self

    def __exit__(self, *_args) -> None:
        self._client.close()

    def repeat(self, the_string: str, count: int) -> str:
        """Call GET /repeat and return the repeated string.

        Example: repeat("ha", 3) -> "hahaha"
        """
        response = self._client.get(
            f"{self.base_url}/repeat",
            params={"the_string": the_string, "count": count},
        )
        response.raise_for_status()
        return response.json()

    def repeat_half(self, the_string: str, count: int) -> str:
        """Call GET /repeat/half and return the repeated string.

        Example: repeat_half("ha", 5) -> "haha"
        """
        response = self._client.get(
            f"{self.base_url}/repeat/half",
            params={"the_string": the_string, "count": count},
        )
        response.raise_for_status()
        return response.json()

    def repeat_third(self, the_string: str, count: int) -> str:
        """Call GET /repeat/third and return the repeated string.

        Example: repeat_third("ha", 7) -> "haha"
        """
        response = self._client.get(
            f"{self.base_url}/repeat/third",
            params={"the_string": the_string, "count": count},
        )
        response.raise_for_status()
        return response.json()


class AsyncRepeatClient:
    def __init__(self, base_url: str = "http://localhost:8000", timeout: float = 5.0):
        self.base_url = base_url
        self.timeout = timeout
        self._client = httpx.AsyncClient(timeout=timeout)

    async def __aenter__(self) -> "AsyncRepeatClient":
        return self

    async def __aexit__(self, *_args) -> None:
        await self._client.aclose()

    async def repeat(self, the_string: str, count: int) -> str:
        """Call GET /repeat and return the repeated string.

        Example: repeat("ha", 3) -> "hahaha"
        """
        response = await self._client.get(
            f"{self.base_url}/repeat",
            params={"the_string": the_string, "count": count},
        )
        response.raise_for_status()
        return response.json()

    async def repeat_half(self, the_string: str, count: int) -> str:
        """Call GET /repeat/half and return the repeated string.

        Example: repeat_half("ha", 5) -> "haha"
        """
        response = await self._client.get(
            f"{self.base_url}/repeat/half",
            params={"the_string": the_string, "count": count},
        )
        response.raise_for_status()
        return response.json()

    async def repeat_third(self, the_string: str, count: int) -> str:
        """Call GET /repeat/third and return the repeated string.

        Example: repeat_third("ha", 7) -> "haha"
        """
        response = await self._client.get(
            f"{self.base_url}/repeat/third",
            params={"the_string": the_string, "count": count},
        )
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    examples = [("ha", 3), ("abc", 9), ("x", 3)]

    print("=== Sync ===")
    with RepeatClient() as client:
        for the_string, count in examples:
            print(client.repeat(the_string, count))
            print(client.repeat_half(the_string, count))
            print(client.repeat_third(the_string, count))

    async def main():
        print("=== Async ===")
        async with AsyncRepeatClient() as client:
            for the_string, count in examples:
                print(await client.repeat(the_string, count))
                print(await client.repeat_half(the_string, count))
                print(await client.repeat_third(the_string, count))

    asyncio.run(main())
