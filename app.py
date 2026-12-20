from flask import Flask, render_template, request
from services.schedule_service import STOPS, query
from services.ai_assistant import ask
from services.tdx_service import live


def create_app():
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 8192

    @app.after_request
    def headers(response):
        response.headers.update({
            "X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer",
            "Content-Security-Policy":"default-src 'self'; script-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'self'",
            "Cache-Control":"no-store"})
        return response

    @app.errorhandler(ValueError)
    def invalid(error):
        return {"error":str(error)},400

    @app.get("/")
    def index():
        return render_template("index.html",stops=STOPS)

    @app.get("/healthz")
    def health():
        return {"status":"ok"}

    @app.get("/api/schedule")
    @app.get("/api/stats")
    def schedule():
        return query(request.args)

    @app.get("/api/live")
    def dynamic():
        return live(request.args.get("route","5815"))

    @app.post("/api/ask")
    def assistant():
        body = request.get_json()
        if not isinstance(body,dict) or not all(isinstance(v,str) for v in body.values()):
            raise ValueError("請使用文字欄位")
        return {"answer":ask(body)}

    return app


app = create_app()
