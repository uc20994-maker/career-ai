from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from fastapi import HTTPException

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"status": "Backend running"}

@app.get("/github/user")
def github_user(token: str):
    if not token:
        raise HTTPException(status_code=400, detail="token query parameter is required")

    headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github.v3+json"}
    try:
        res = requests.get("https://api.github.com/user", headers=headers, timeout=10)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=str(e))

    if res.status_code != 200:
        raise HTTPException(status_code=res.status_code, detail=res.json())

    return res.json()

