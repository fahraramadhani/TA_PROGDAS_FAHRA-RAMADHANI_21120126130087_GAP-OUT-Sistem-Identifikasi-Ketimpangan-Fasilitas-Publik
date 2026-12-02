from flask import render_template_string, session
from database import db

BASE_LAYOUT = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GAP-OUT | Satu Data Pelaporan Ketimpangan Fasilitas Publik</title>
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 36 36'%3E%3Cpolygon points='4,4 22,13 22,33 4,24' fill='%230A2540'/%3E%3Cpolygon points='13,9 31,18 31,35 13,26' fill='%230066CC'/%3E%3C/svg%3E">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {
            --navy: #0A2540;
            --blue-main: #0066CC;
            --blue-sky: #0284C7;
            --blue-soft: #EFF6FF;
            --blue-border: #BFDBFE;
            --text-dark: #0F172A;
            --text-muted: #475569;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
        body { background: #FFFFFF; color: var(--text-dark); display: flex; flex-direction: column; min-height: 100vh; }

        nav {
            position: sticky; top: 0; z-index: 100;
            background: #FFFFFF; border-bottom: 1px solid #E2E8F0;
            padding: 14px 6%; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;
        }
        .brand { display: flex; align-items: center; gap: 12px; text-decoration: none; }
        .brand-title { font-size: 18px; font-weight: 800; color: var(--navy); letter-spacing: 0.3px; }
        .brand-sub { font-size: 10px; font-weight: 700; color: var(--blue-sky); display: block; letter-spacing: 0.5px; }
        .nav-links { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
        .nav-links a {
            text-decoration: none; color: #1E293B; font-size: 14px; font-weight: 500;
            padding: 8px 12px; border-radius: 6px; transition: 0.2s;
        }
        .nav-links a:hover, .nav-links a.active { background: var(--blue-soft); color: var(--blue-main); font-weight: 700; }
        .nav-links a.btn-laporkan { background: #E0F2FE; color: var(--blue-main); font-weight: 700; }
        .nav-links a.btn-signin {
            border: 1px solid #CBD5E1; color: var(--navy); font-weight: 700; padding: 7px 14px; margin-left: 6px; background: #FFFFFF;
        }
        .nav-links a.btn-signin:hover { border-color: var(--blue-main); color: var(--blue-main); background: var(--blue-soft); }
        .nav-links a.btn-login { background: var(--blue-main); color: #FFFFFF; font-weight: 700; padding: 8px 16px; margin-left: 2px; }
        .nav-links a.btn-login:hover { background: #004C99; color: #FFFFFF; }

        main { flex: 1; }
        .container { padding: 36px 6%; }
        .bg-soft { background: #F8FAFC; }

        @keyframes floatSlow { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-8px); } }
        @keyframes pulseBar { 0%, 100% { transform: scaleY(1); } 50% { transform: scaleY(0.72); } }
        .motion-svg { width: 100%; max-width: 420px; margin: auto; display: block; animation: floatSlow 4s ease-in-out infinite; }
        .anim-bar-1 { transform-origin: bottom; animation: pulseBar 2.8s ease-in-out infinite; }
        .anim-bar-2 { transform-origin: bottom; animation: pulseBar 3.4s ease-in-out infinite 0.4s; }
        .anim-bar-3 { transform-origin: bottom; animation: pulseBar 3.1s ease-in-out infinite 0.8s; }

        .sec-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 22px; }
        .sec-title { font-size: 22px; font-weight: 800; color: var(--text-dark); }
        .sec-title span { color: var(--blue-main); }
        .btn-outline {
            text-decoration: none; font-size: 13px; font-weight: 600; color: var(--navy);
            border: 1px solid #CBD5E1; padding: 7px 14px; border-radius: 6px; background: #FFF;
        }
        .btn-outline:hover { border-color: var(--blue-main); color: var(--blue-main); }
        .btn-primary {
            background: var(--blue-main); color: #FFF; border: none; padding: 10px 18px;
            border-radius: 6px; font-weight: 700; font-size: 13px; cursor: pointer; text-decoration: none; display: inline-block;
        }
        .btn-primary:hover { background: #0052A3; }

        .card { background: #FFF; border: 1px solid #E2E8F0; border-radius: 10px; padding: 20px; box-shadow: 0 2px 10px rgba(10,37,64,0.03); }
        .badge { padding: 4px 10px; border-radius: 12px; font-size: 11px; font-weight: 700; display: inline-block; }
        .b-tinggi { background: #0A2540; color: #FFF; }
        .b-sedang { background: #0284C7; color: #FFF; }
        .b-rendah { background: #E0F2FE; color: #0369A1; }

        .form-grp { margin-bottom: 14px; }
        .form-grp label { display: block; font-size: 13px; font-weight: 700; margin-bottom: 5px; color: #334155; }
        .form-grp input, .form-grp select, .form-grp textarea {
            width: 100%; padding: 10px 12px; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 14px; background: #F8FAFC;
        }
        .form-grp input:focus, .form-grp select:focus, .form-grp textarea:focus {
            outline: none; border-color: var(--blue-main); background: #FFF;
        }

        .status-dot {
            display: inline-block; width: 8px; height: 8px; border-radius: 50%;
            background: #38BDF8; margin-right: 6px;
        }

        footer { background: var(--navy); color: #CBD5E1; padding: 36px 6% 24px; margin-top: auto; }
        .footer-grid { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 24px; padding-bottom: 24px; border-bottom: 1px solid rgba(255,255,255,0.12); }
        .footer-links { display: flex; gap: 18px; flex-wrap: wrap; margin-top: 16px; font-size: 13px; }
        .footer-links a { color: #93C5FD; text-decoration: none; }
        .footer-links a:hover { text-decoration: underline; }
    </style>
</head>
<body>

<nav>
    <a href="/" class="brand">
        <svg width="36" height="36" viewBox="0 0 36 36">
            <polygon points="4,4 22,13 22,33 4,24" fill="#0A2540"/>
            <polygon points="13,9 31,18 31,35 13,26" fill="#0066CC"/>
        </svg>
        <div>
            <span class="brand-title">GAP-OUT</span>
            <span class="brand-sub">SATU DATA FASILITAS PUBLIK</span>
        </div>
    </a>
    <div class="nav-links">
        <a href="/" class="{% if active_page == 'beranda' %}active{% endif %}">Beranda</a>
        <a href="/laporkan" class="btn-laporkan {% if active_page == 'laporkan' %}active{% endif %}">Laporkan</a>
        <a href="/database" class="{% if active_page == 'database' %}active{% endif %}">Database Laporan</a>
        <a href="/insight" class="{% if active_page == 'insight' %}active{% endif %}">Data Insight</a>
        <a href="/regulasi" class="{% if active_page == 'regulasi' %}active{% endif %}">Regulasi Laporan</a>
        <a href="/berita" class="{% if active_page == 'berita' %}active{% endif %}">Berita</a>
        <a href="/tentang" class="{% if active_page == 'tentang' %}active{% endif %}">Tentang</a>
        {% if user_login %}
            <a href="/logout" class="btn-login" style="background:#0A2540;">{{ user_login }} (Keluar)</a>
        {% else %}
            <a href="/login?tab=signin" class="btn-signin {% if active_page == 'login' %}active{% endif %}">Sign In</a>
            <a href="/login?tab=signup" class="btn-login">Sign Up</a>
        {% endif %}
    </div>
</nav>

<main>
    {{ body_content | safe }}
</main>

<footer>
    <div class="footer-grid">
        <div>
            <h3 style="color:#FFF; font-size:17px; margin-bottom:6px;">GAP-OUT • Portal Satu Data Ketimpangan Fasilitas Publik</h3>
            <p style="font-size:13px; max-width:650px; line-height:1.6;">Sistem pelaporan partisipatif masyarakat dan referensi satu data untuk mengidentifikasi ketimpangan distribusi fasilitas publik wilayah tertinggal secara transparan.</p>
        </div>
        <div style="text-align:right;">
            <span style="background:rgba(2,132,199,0.25); border:1px solid #38BDF8; color:#BAE6FD; padding:6px 14px; border-radius:20px; font-size:12px; font-weight:600;">
                <span class="status-dot"></span>Antrean Kurasi: {{ total_antrean }} Tiket
            </span>
        </div>
    </div>
    <div class="footer-links">
        <a href="/">Beranda</a>
        <a href="/laporkan">Laporkan Ketimpangan</a>
        <a href="/database">Database Laporan</a>
        <a href="/insight">Data Insight</a>
        <a href="/regulasi">Regulasi Laporan</a>
        <a href="/tentang">Tentang & Hubungi Kami</a>
    </div>
</footer>

</body>
</html>
"""

def render_page(body_content, active_page, **kwargs):
    user_login = session.get("user_login")
    kwargs.setdefault("user_login", user_login)
    rendered_body = render_template_string(body_content, **kwargs)
    return render_template_string(
        BASE_LAYOUT,
        body_content=rendered_body,
        active_page=active_page,
        user_login=user_login,
        total_antrean=len(db.antrean_verifikasi),
    )