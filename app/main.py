from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .rewrite import rewrite_text

app = FastAPI(title="Moodify")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the static folder at /static
app.mount("/static", StaticFiles(directory="static"), name="static")


class RewriteRequest(BaseModel):
    text: str
    emotion: str
    emoji: bool = True


@app.post("/api/rewrite")
async def api_rewrite(req: RewriteRequest):
    """Rewrite input text into the requested emotion."""
    out = rewrite_text(req.text, req.emotion, req.emoji)
    return JSONResponse({"rewritten": out})


@app.get("/")
async def root():
    # Serve the single-page UI at the root for convenience
    return FileResponse("static/index.html")
