from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

@router.get("/project-docs", response_class=HTMLResponse)
async def project_docs():
    html = """
    <html>
      <head>
        <title>Project Docs</title>
      </head>
      <body>
        <h1>Project Docs</h1>
        <p>Full project documentation is served at <a href="/docs">/docs</a>.</p>
        <p>For API docs, visit <a href="/api-docs">/api-docs</a>.</p>
      </body>
    </html>
    """
    return html
