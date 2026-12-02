
import httpx


class CrossrefClient:
    BASE_URL = "https://api.crossref.org/works"

    async def search(self, title: str) -> list[dict]:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                self.BASE_URL,
                params={
                    "query.bibliographic": title,
                    "rows": 5,
                },
            )

            response.raise_for_status()
            data = response.json()

        papers = data["message"]["items"]

        return [
            {
                "title": paper.get("title", [None])[0],
                "doi": paper.get("DOI"),
                "year": (
                    paper.get("published", {})
                    .get("date-parts", [[None]])[0][0]
                ),
            }
            for paper in papers
        ]
