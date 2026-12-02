from fastapi import FastAPI, status
# Imports pydantics
from pydantic import BaseModel, Field

# from the providere
from app.providers.crossref import CrossrefClient




#  This is the name and version
app = FastAPI(
    title="MScholar API",
    version="0.1.0"
)


# health status
@app.get("/health", status_code=status.HTTP_200_OK)
def health():
    return {"status": "ok"}


class PaperQuery(BaseModel):
    title: str = Field(min_length=3, max_length=500)


@app.post("/api/v1/paper-resolutions",
    status_code=status.HTTP_200_OK)
async def receive_paper(request: PaperQuery):
    title = " ".join(request.title.split())

    papers = await CrossrefClient().search(title)

    return {
        "query": title,
        "papers": papers
    }


