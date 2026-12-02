uv init backend --app

cd backend
uv add "fastapi[standard]"
uv add --dev pytest httpx