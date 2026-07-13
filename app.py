from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from services.verifier import fact_check

app = FastAPI(title="VerifAI")
print("APP.PY LOADED")

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
        }
    )


@app.post("/verify", response_class=HTMLResponse)
async def verify(request: Request, claim: str = Form(...)):

    result = fact_check(claim)

    return templates.TemplateResponse(
        "result.html",
        {
            "request": request,
            "result": result
        }
    )