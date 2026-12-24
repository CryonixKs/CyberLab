from flask import Flask, render_template, make_response

app = Flask(__name__)

@app.after_request
def add_security_headers(response):
    # Security headers for the starter application.
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "img-src 'self' data:; "
        "object-src 'none'; "
        "base-uri 'self'; "
        "frame-ancestors 'none'"
    )
    return response

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/health")
def health():
    return {"status": "ok", "app": "CyberLab"}

if __name__ == "__main__":
    # Keep the training server on this computer only.
    app.run(host="127.0.0.1", port=5000, debug=False)
