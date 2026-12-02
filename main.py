import os
from flask import Flask
from beranda import beranda_bp
from laporkan import laporkan_bp
from daftar_data import daftar_data_bp
from insight import insight_bp
from regulasi import regulasi_bp
from berita import berita_bp
from tentang import tentang_bp
from login import login_bp

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "gap-out-satu-data-2026")

# Daftarkan semua file halaman (Blueprints)
app.register_blueprint(beranda_bp)
app.register_blueprint(laporkan_bp)
app.register_blueprint(daftar_data_bp)
app.register_blueprint(insight_bp)
app.register_blueprint(regulasi_bp)
app.register_blueprint(berita_bp)
app.register_blueprint(tentang_bp)
app.register_blueprint(login_bp)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)