from fasthtml.common import *
from tabs import register_routes
from tabs.base64 import page_base64
from tabs.jwt import page_jwt

hdrs = picocondlink
app = FastHTML(default_hdrs=True, hdrs=hdrs)


@app.route("/")
def index():
    return page_base64(), page_jwt()


register_routes(app)
serve()
