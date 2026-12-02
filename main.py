from flask import Flask, request, redirect, url_for, session
from beranda import beranda_bp
from laporkan import laporkan_bp
from daftar_data import daftar_data_bp
from insight import insight_bp
from regulasi import regulasi_bp
from berita import berita_bp
from tentang import tentang_bp
from login import login_bp

app = Flask(__name__)
app.secret_key = "gapout-secret-key"

app.register_blueprint(beranda_bp)
app.register_blueprint(laporkan_bp)
app.register_blueprint(daftar_data_bp)
app.register_blueprint(insight_bp)
app.register_blueprint(regulasi_bp)
app.register_blueprint(berita_bp)
app.register_blueprint(tentang_bp)
app.register_blueprint(login_bp)


@app.before_request
def cek_gerbang_login():
    halaman_publik = {"login.login", "static"}
    if request.endpoint in halaman_publik:
        return None
    if not session.get("user_login"):
        return redirect(url_for("login.login"))


if __name__ == "__main__":
    app.run(debug=True)