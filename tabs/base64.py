from fasthtml.common import *
import base64, binascii

ar = APIRouter("/base64")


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


def to_b64(s: str) -> str:
    return "" if not s else base64.b64encode(s.encode()).decode()


def from_b64(s: str) -> tuple[str, bool]:
    if not s:
        return "", True
    try:
        return base64.b64decode(s, validate=True).decode(), True
    except (binascii.Error, UnicodeDecodeError):
        try:
            return base64.b64decode(s + "==").decode(), True
        except Exception:
            return "", False


def update_fields(source: str, mode: str):
    if mode == "left":
        return textarea(
            "Base64",
            "b64right",
            "#b64left-wrap",
            post_from_b64,
            to_b64(source),
            "…or paste Base64 here",
        )
    elif mode == "right":
        decoded, ok = from_b64(source)
        placeholder = (
            "Invalid Base64" if not ok and source else "Type b64left text here…"
        )
        return textarea(
            "b64left text",
            "b64left",
            "#b64right-wrap",
            post_to_b64,
            decoded,
            placeholder,
        )


def page_base64():
    return Section(
        H2("Base64 encoder/decoder"),
        Div(
            textarea(
                "b64left text",
                "b64left",
                "#b64right-wrap",
                post_to_b64,
                "",
                "Type b64left text here…",
            ),
            textarea(
                "Base64",
                "b64right",
                "#b64left-wrap",
                post_from_b64,
                "",
                "…or paste Base64 here",
            ),
            style="display:grid; gap:1rem; grid-template-columns: 1fr 1fr; align-items:start;",
        ),
        style="max-width: 900px; margin: 2rem auto;",
    )


@ar.post("/to-b64")
def post_to_b64(b64left: str = ""):
    return update_fields(b64left, "left")


@ar.post("/from-b64")
def post_from_b64(b64right: str = ""):
    return update_fields(b64right, "right")
