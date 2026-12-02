from flask import Blueprint, request, redirect, url_for, session
from database import db, DAFTAR_TOPIK
from layout import render_page

daftar_data_bp = Blueprint("daftar_data", __name__)

DATABASE_HTML = """
<section class="container bg-soft">
    <div style="display:grid; grid-template-columns:260px 1fr; gap:24px; align-items:start;">
        <div class="card">
            <h3 style="font-size:15px; color:#0A2540; margin-bottom:14px;">Filter Data</h3>
            <form action="/database" method="GET">
                <div class="form-grp">
                    <label>Kata Kunci</label>
                    <input type="text" name="q" value="{{ keyword }}" placeholder="Cari wilayah/tiket/instansi...">
                </div>
                <div class="form-grp">
                    <label>Topik Data</label>
                    <select name="topik">
                        <option value="Semua Topik" {% if topik_aktif == 'Semua Topik' %}selected{% endif %}>Semua Topik</option>
                        {% for t in daftar_topik %}
                        <option value="{{ t.nama }}" {% if topik_aktif == t.nama %}selected{% endif %}>{{ t.nama }}</option>
                        {% endfor %}
                    </select>
                </div>
                <div class="form-grp">
                    <label>Klasifikasi Prioritas</label>
                    <select name="prioritas">
                        <option value="Semua" {% if prio_aktif == 'Semua' %}selected{% endif %}>Semua Klasifikasi</option>
                        <option value="Prioritas Tinggi" {% if prio_aktif == 'Prioritas Tinggi' %}selected{% endif %}>Prioritas Tinggi</option>
                        <option value="Perlu Penanganan" {% if prio_aktif == 'Perlu Penanganan' %}selected{% endif %}>Perlu Penanganan</option>
                        <option value="Pemantauan Rutin" {% if prio_aktif == 'Pemantauan Rutin' %}selected{% endif %}>Pemantauan Rutin</option>
                    </select>
                </div>
                <button type="submit" class="btn-primary" style="width:100%;">Terapkan Filter</button>
                <a href="/database" style="display:block; text-align:center; margin-top:8px; font-size:12px; color:#0066CC; text-decoration:none;">Reset Filter</a>
            </form>
        </div>

        <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
                <h2 style="font-size:20px; color:#0A2540;">{{ laporan_list|length }} Laporan Terverifikasi</h2>
                {% if user_login and ada_undo %}
                <form action="/undo" method="POST">
                    <button type="submit" class="btn-primary" style="background:#0A2540; font-size:12px;">Batalkan Verifikasi Terakhir</button>
                </form>
                {% endif %}
            </div>

            {% if hapus_tiket %}
            <div style="background:#FEF2F2; border:1px solid #FECACA; color:#991B1B; padding:10px 14px; border-radius:8px; margin-bottom:14px; font-size:13px;">
                Laporan <strong>{{ hapus_tiket }}</strong> berhasil dihapus.
            </div>
            {% endif %}

            {% for item in laporan_list %}
            <div class="card" style="margin-bottom:14px;">
                <div style="display:flex; justify-content:space-between; align-items:start; gap:12px; margin-bottom:6px; flex-wrap:wrap;">
                    <h3 style="font-size:16px; color:#0066CC;">[{{ item.tiket }}] {{ item.wilayah }} — {{ item.topik }}</h3>
                    <div style="display:flex; align-items:center; gap:8px;">
                        {% set prio = item.get_prioritas() %}
                        <span class="badge {% if prio == 'Prioritas Tinggi' %}b-tinggi{% elif prio == 'Perlu Penanganan' %}b-sedang{% else %}b-rendah{% endif %}">
                            {{ prio }} ({{ item.urgensi }}/10)
                        </span>
                        <form action="/hapus-laporan" method="POST" style="margin:0;" onsubmit="return confirm('Hapus laporan {{ item.tiket }}?');">
                            <input type="hidden" name="tiket" value="{{ item.tiket }}">
                            <input type="hidden" name="next" value="/database">
                            <button type="submit" style="background:#FEF2F2; color:#DC2626; border:1px solid #FECACA; font-size:11px; font-weight:700; padding:4px 10px; border-radius:6px; cursor:pointer;">Hapus</button>
                        </form>
                    </div>
                </div>
                <div style="font-size:12px; color:#0A2540; font-weight:600; margin-bottom:4px;">Instansi: {{ item.instansi }}</div>
                <p style="font-size:13px; color:#334155; margin-bottom:10px;">{{ item.deskripsi }}</p>
                <div style="font-size:11px; color:#64748B;">Pelapor: <strong>{{ item.pelapor }}</strong> • Dipublikasikan: {{ item.tanggal }}</div>
            </div>
            {% endfor %}
        </div>
    </div>
</section>
"""

@daftar_data_bp.route("/database")
def database():
    keyword = request.args.get("q", "")
    topik = request.args.get("topik", "Semua Topik")
    prioritas = request.args.get("prioritas", "Semua")
    hapus_tiket = request.args.get("deleted")
    hasil = db.filter_data(keyword, topik, prioritas)

    return render_page(
        DATABASE_HTML,
        "database",
        daftar_topik=DAFTAR_TOPIK,
        laporan_list=hasil,
        keyword=keyword,
        topik_aktif=topik,
        prio_aktif=prioritas,
        hapus_tiket=hapus_tiket,
        ada_undo=len(db.riwayat_undo) > 0,
    )

@daftar_data_bp.route("/undo", methods=["POST"])
def undo():
    if not session.get("user_login"):
        return redirect(url_for("login.login"))
    db.undo_terakhir()
    return redirect(url_for("daftar_data.database"))