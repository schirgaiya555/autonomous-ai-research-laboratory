from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from .routes import router

app = FastAPI(
    title="Autonomous AI Research Laboratory API",
    description="Codex-built FastAPI app serving the project web interface and docs.",
    version="0.1.0",
    docs_url="/api-docs",
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(router)
app.mount("/docs", StaticFiles(directory="../docs", html=True), name="docs")

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
      <head>
        <title>Autonomous AI Research Laboratory</title>
      </head>
      <body>
        <h1>Autonomous AI Research Laboratory</h1>
        <p>Project docs are available at <a href="/docs">/docs</a>.</p>
        <p>API docs are available at <a href="/api-docs">/api-docs</a>.</p>
        <p>Frontend development is available separately at <a href="http://localhost:3000">http://localhost:3000</a>.</p>
      </body>
    </html>
    """

@app.get("/health")
async def health():
    return {"status": "ok"}
