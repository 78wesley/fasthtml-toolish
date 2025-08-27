from fasthtml.common import *
import jwt

ar = APIRouter("/jwt")

SECRET_KEY = "your-secret-key"  # In production, use a secure secret key from environment variables


def textarea(label, id, target, endpoint, value="", placeholder="", rows=10):
    return Div(
        Label(label, _for=id, cls="text-sm"),
        Textarea(
            value,
            id=id,
            name=id,
            placeholder=placeholder,
            rows=rows,
            hx_post=endpoint,
            hx_trigger="keyup changed delay:300ms",
            hx_target=target,
            hx_swap="outerHTML",
            style="width:100%;",
        ),
        id=f"{id}-wrap",
    )


def to_jwt(s: str) -> str:
    if not s:
        return ""
    try:
        # Attempt to parse the input as JSON
        payload = eval(
            s
        )  # Note: In production, use json.loads with proper error handling
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    except Exception as e:
        return f"Error: {str(e)}"


def from_jwt(s: str) -> tuple[str, bool]:
    if not s:
        return "", True
    try:
        decoded = jwt.decode(s, SECRET_KEY, algorithms=["HS256"])
        return str(decoded), True
    except Exception as e:
        return str(e), False


def update_fields(source: str, mode: str):
    if mode == "left":
        return textarea(
            "JWT Token",
            "jwtright",
            "#jwtleft-wrap",
            post_from_jwt,
            to_jwt(source),
            "…or paste JWT token here",
        )
    elif mode == "right":
        decoded, ok = from_jwt(source)
        placeholder = (
            "Invalid JWT Token" if not ok and source else "Type JSON payload here…"
        )
        return textarea(
            "JSON Payload",
            "jwtleft",
            "#jwtright-wrap",
            post_to_jwt,
            decoded,
            placeholder,
        )


def page_jwt():
    return Section(
        H2("JWT encoder/decoder"),
        Div(
            textarea(
                "JSON Payload",
                "jwtleft",
                "#jwtright-wrap",
                post_to_jwt,
                "",
                "Type JSON payload here…",
            ),
            textarea(
                "JWT Token",
                "jwtright",
                "#jwtleft-wrap",
                post_from_jwt,
                "",
                "…or paste JWT token here",
            ),
            style="display:grid; gap:1rem; grid-template-columns: 1fr 1fr; align-items:start;",
        ),
        style="max-width: 900px; margin: 2rem auto;",
    )


@ar.post("/to-jwt")
def post_to_jwt(jwtleft: str = ""):
    return update_fields(jwtleft, "left")


@ar.post("/from-jwt")
def post_from_jwt(jwtright: str = ""):
    return update_fields(jwtright, "right")
