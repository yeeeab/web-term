from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from fastapi import Cookie
from fastapi.responses import RedirectResponse

templates = Jinja2Templates(directory="src/app/templates")
router = APIRouter()

@router.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

API_BASE_URL = "/api/v1"

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, access_token: str | None = Cookie(default=None)):
    # access_token 쿠키가 없으면 로그인 페이지로
    if not access_token:
        return RedirectResponse(url="/login", status_code=302)

    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "api_base_url": API_BASE_URL}
    )

@router.get("/logout")
def logout():
    resp = RedirectResponse(url="/", status_code=302)
    resp.delete_cookie("access_token")
    resp.delete_cookie("refresh_token")
    return resp


def _require_login(access_token: str | None):
    if not access_token:
        return RedirectResponse(url="/login", status_code=302)
    return None


@router.get("/routines", response_class=HTMLResponse)
def routines_page(request: Request, access_token: str | None = Cookie(default=None)):
    rr = _require_login(access_token)
    if rr:
        return rr
    return templates.TemplateResponse("routines_list.html", {"request": request, "api_base_url": API_BASE_URL})


@router.get("/routines/new", response_class=HTMLResponse)
def routines_new_page(request: Request, access_token: str | None = Cookie(default=None)):
    rr = _require_login(access_token)
    if rr:
        return rr
    return templates.TemplateResponse("routine_new.html", {"request": request, "api_base_url": API_BASE_URL})

def _require_login(access_token: str | None):
    if not access_token:
        return RedirectResponse(url="/login", status_code=302)
    return None


@router.get("/timer", response_class=HTMLResponse)
def timer_page(request: Request, access_token: str | None = Cookie(default=None)):
    rr = _require_login(access_token)
    if rr:
        return rr
    return templates.TemplateResponse("timer.html", {"request": request, "api_base_url": API_BASE_URL})


@router.get("/sessions", response_class=HTMLResponse)
def sessions_page(request: Request, access_token: str | None = Cookie(default=None)):
    rr = _require_login(access_token)
    if rr:
        return rr
    return templates.TemplateResponse("sessions_list.html", {"request": request, "api_base_url": API_BASE_URL})