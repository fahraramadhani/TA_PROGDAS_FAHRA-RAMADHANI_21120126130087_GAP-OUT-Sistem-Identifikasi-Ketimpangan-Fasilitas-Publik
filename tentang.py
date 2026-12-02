from flask import Blueprint, request
from database import db
from layout import render_page

tentang_bp = Blueprint("tentang", __name__)

TENTANG_HTML = """
<section class="container bg-soft">
    <div style="max-width:860px; margin:auto;">
        <h2 class="sec-title" style="text-align:left;">Tentang <span>GAP-OUT</span></h2>
        <div class="card" style="margin-bottom:24px;">
            <p style="font-size:14px; color:#334155; line-height:1.7;">
                <strong>GAP-OUT</strong> adalah portal pelaporan masyarakat dan referensi satu data untuk mengidentifikasi ketimpangan distribusi fasilitas publik (kesehatan, pendidikan, infrastruktur, dan air bersih) di wilayah yang kurang terlayani. Dengan memadukan partisipasi warga dan kurasi data terbuka, GAP-OUT membantu memetakan prioritas intervensi secara objektif.
            </p>
        </div>

        <div class="card">
            <h3 style="font-size:17px; color:#0A2540; margin-bottom:12px;">Hubungi Tim Kurasi</h3>
            {% if pesan_terkirim %}
            <div style="background:#EFF6FF; border:1px solid #38BDF8; color:#0A2540; padding:10px 14px; border-radius:6px; margin-bottom:14px; font-size:13px;">
                Terima kasih. Pesan Anda telah diterima oleh tim kurasi GAP-OUT.
            </div>
            {% endif %}
            <form action="/tentang" method="POST">
                <div class="form-grp">
                    <label>Nama Lengkap</label>
                    <input type="text" name="nama" required>
                </div>
                <div class="form-grp">
                    <label>Subjek</label>
                    <input type="text" name="subjek" required>
                </div>
                <div class="form-grp">
                    <label>Pesan</label>
                    <textarea name="pesan" rows="3" required></textarea>
                </div>
                <button type="submit" class="btn-primary">Kirim Pesan</button>
            </form>
        </div>
    </div>
</section>
"""

@tentang_bp.route("/tentang", methods=["GET", "POST"])
def tentang():
    pesan_terkirim = False
    if request.method == "POST":
        db.pesan_kontak.append({
            "nama": request.form.get("nama"),
            "subjek": request.form.get("subjek"),
            "pesan": request.form.get("pesan"),
        })
        pesan_terkirim = True
    return render_page(TENTANG_HTML, "tentang", pesan_terkirim=pesan_terkirim)