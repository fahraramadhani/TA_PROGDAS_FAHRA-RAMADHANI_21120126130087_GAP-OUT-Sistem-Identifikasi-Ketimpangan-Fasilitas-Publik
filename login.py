from flask import Blueprint, request, redirect, url_for, session, render_template_string
from database import db

login_bp = Blueprint("login", __name__)

GATE_LOGIN_HTML = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GAP-OUT | Sign In & Sign Up</title>
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 36 36'%3E%3Cpolygon points='4,4 22,13 22,33 4,24' fill='%230A2540'/%3E%3Cpolygon points='13,9 31,18 31,35 13,26' fill='%230066CC'/%3E%3C/svg%3E">
    <style>
        :root {
            --navy: #0A2540;
            --blue-main: #0066CC;
            --blue-sky: #0284C7;
            --text-dark: #0F172A;
            --text-muted: #64748B;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
        body {
            min-height: 100vh;
            background-color: #0A2540;
            background-image:
                radial-gradient(circle at 18% 20%, rgba(2, 132, 199, 0.35) 0%, transparent 45%),
                radial-gradient(circle at 82% 80%, rgba(0, 102, 204, 0.45) 0%, transparent 50%),
                linear-gradient(135deg, #0A2540 0%, #0D355E 50%, #005BB5 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 32px 20px;
            color: var(--text-dark);
        }
        .auth-card {
            max-width: 560px;
            width: 100%;
            background: #FFFFFF;
            border-radius: 16px;
            padding: 44px 48px;
            box-shadow: 0 24px 60px rgba(4, 16, 32, 0.38);
            border: 1px solid rgba(255, 255, 255, 0.15);
        }
        .brand-header {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 14px;
            margin-bottom: 26px;
        }
        .brand-title {
            font-size: 24px;
            font-weight: 800;
            color: var(--navy);
            letter-spacing: 0.5px;
            line-height: 1.15;
        }
        .brand-sub {
            font-size: 11px;
            font-weight: 700;
            color: var(--blue-sky);
            display: block;
            letter-spacing: 0.7px;
            margin-top: 2px;
        }
        .tab-bar {
            display: grid;
            grid-template-columns: 1fr 1fr;
            background: #F1F5F9;
            padding: 5px;
            border-radius: 10px;
            margin-bottom: 26px;
        }
        .tab-btn {
            border: none;
            background: transparent;
            padding: 11px 14px;
            font-size: 14.5px;
            font-weight: 700;
            color: #64748B;
            border-radius: 8px;
            cursor: pointer;
            transition: 0.2s;
        }
        .tab-btn.active {
            background: #FFFFFF;
            color: var(--blue-main);
            box-shadow: 0 2px 8px rgba(10, 37, 64, 0.1);
        }
        .form-head {
            margin-bottom: 20px;
        }
        .form-head h2 {
            font-size: 20px;
            font-weight: 800;
            color: var(--navy);
            margin-bottom: 4px;
        }
        .form-head p {
            font-size: 13.5px;
            color: var(--text-muted);
            line-height: 1.5;
        }
        .row-2 {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
        }
        .form-grp { margin-bottom: 16px; }
        .form-grp label {
            display: block;
            font-size: 13.5px;
            font-weight: 700;
            margin-bottom: 6px;
            color: #1E293B;
        }
        .form-grp input, .form-grp select {
            width: 100%;
            padding: 12px 14px;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            font-size: 14.5px;
            background: #F8FAFC;
            color: var(--text-dark);
            transition: 0.2s;
        }
        .form-grp input:focus, .form-grp select:focus {
            outline: none;
            border-color: var(--blue-main);
            background: #FFFFFF;
            box-shadow: 0 0 0 3px rgba(0, 102, 204, 0.14);
        }
        .btn-submit {
            width: 100%;
            background: var(--blue-main);
            color: #FFFFFF;
            border: none;
            padding: 13px 16px;
            border-radius: 8px;
            font-size: 15px;
            font-weight: 700;
            cursor: pointer;
            margin-top: 8px;
            transition: 0.2s;
        }
        .btn-submit:hover {
            background: #004C99;
            transform: translateY(-1px);
        }
        .alert-err {
            background: #FEF2F2;
            border: 1px solid #FECACA;
            color: #991B1B;
            padding: 12px 14px;
            border-radius: 8px;
            font-size: 13.5px;
            margin-bottom: 18px;
            line-height: 1.5;
        }
        .alert-ok {
            background: #EFF6FF;
            border: 1px solid #93C5FD;
            color: #0A2540;
            padding: 12px 14px;
            border-radius: 8px;
            font-size: 13.5px;
            margin-bottom: 18px;
            line-height: 1.5;
        }
        @media (max-width: 600px) {
            .auth-card { padding: 30px 22px; }
            .row-2 { grid-template-columns: 1fr; gap: 0; }
        }
    </style>
</head>
<body>

<div class="auth-card">
    <div class="brand-header">
        <svg width="42" height="42" viewBox="0 0 36 36">
            <polygon points="4,4 22,13 22,33 4,24" fill="#0A2540"/>
            <polygon points="13,9 31,18 31,35 13,26" fill="#0066CC"/>
        </svg>
        <div>
            <span class="brand-title">GAP-OUT</span>
            <span class="brand-sub">SATU DATA FASILITAS PUBLIK</span>
        </div>
    </div>

    <div class="tab-bar">
        <button type="button" id="btnTabSignin" class="tab-btn {% if active_tab != 'signup' %}active{% endif %}" onclick="pilihTab('signin')">Sign In</button>
        <button type="button" id="btnTabSignup" class="tab-btn {% if active_tab == 'signup' %}active{% endif %}" onclick="pilihTab('signup')">Sign Up</button>
    </div>

    {% if error_msg %}
    <div class="alert-err">{{ error_msg }}</div>
    {% endif %}

    {% if success_msg %}
    <div class="alert-ok">{{ success_msg }}</div>
    {% endif %}

    <!-- FORM SIGN IN -->
    <form id="formSignin" action="/login" method="POST" style="display: {% if active_tab == 'signup' %}none{% else %}block{% endif %};">
        <input type="hidden" name="action" value="signin">
        <div class="form-head">
            <h2>Masuk ke Portal</h2>
            <p>Gunakan akun terdaftar untuk mengakses pelaporan dan database fasilitas publik.</p>
        </div>
        <div class="form-grp">
            <label>Email atau Username</label>
            <input type="text" name="identifier" value="{{ prefill_email }}" placeholder="Masukkan email atau username" required>
        </div>
        <div class="form-grp">
            <label>Kata Sandi</label>
            <input type="password" name="password" placeholder="Masukkan kata sandi" required>
        </div>
        <button type="submit" class="btn-submit">Sign In</button>
    </form>

    <!-- FORM SIGN UP -->
    <form id="formSignup" action="/login" method="POST" style="display: {% if active_tab == 'signup' %}block{% else %}none{% endif %};">
        <input type="hidden" name="action" value="signup">
        <div class="form-head">
            <h2>Buat Akun Baru</h2>
            <p>Lengkapi identitas pelapor di bawah ini untuk mulai mengirimkan laporan.</p>
        </div>
        <div class="row-2">
            <div class="form-grp">
                <label>Nama Lengkap / Komunitas</label>
                <input type="text" name="nama" placeholder="Contoh: Fahra Ramadhani" required>
            </div>
            <div class="form-grp">
                <label>Username</label>
                <input type="text" name="username" placeholder="Contoh: fahraramadhani" required>
            </div>
        </div>
        <div class="row-2">
            <div class="form-grp">
                <label>Alamat Email</label>
                <input type="email" name="email" placeholder="nama@email.com" required>
            </div>
            <div class="form-grp">
                <label>Peran Pengguna</label>
                <select name="peran">
                    <option value="Masyarakat / Pelapor">Masyarakat / Pelapor</option>
                    <option value="Relawan / Komunitas Daerah">Relawan / Komunitas Daerah</option>
                    <option value="Akademisi / Peneliti">Akademisi / Peneliti</option>
                    <option value="Kurator Data">Kurator Data</option>
                </select>
            </div>
        </div>
        <div class="form-grp">
            <label>Buat Kata Sandi</label>
            <input type="password" name="password" placeholder="Minimal 5 karakter" required>
        </div>
        <button type="submit" class="btn-submit">Sign Up</button>
    </form>
</div>

<script>
function pilihTab(tab) {
    const isSignup = (tab === "signup");
    document.getElementById("formSignin").style.display = isSignup ? "none" : "block";
    document.getElementById("formSignup").style.display = isSignup ? "block" : "none";
    document.getElementById("btnTabSignin").classList.toggle("active", !isSignup);
    document.getElementById("btnTabSignup").classList.toggle("active", isSignup);
}
</script>

</body>
</html>
"""


@login_bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_login"):
        return redirect(url_for("beranda.index"))

    active_tab = request.args.get("tab", "signin")
    error_msg = None
    success_msg = None
    prefill_email = ""

    if request.method == "POST":
        action = request.form.get("action", "signin")

        if action == "signup":
            nama = request.form.get("nama", "").strip()
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "").strip()
            peran = request.form.get("peran", "Masyarakat / Pelapor")

            sukses, hasil = db.registrasi_pengguna(nama, username, email, password, peran)
            if sukses:
                active_tab = "signin"
                prefill_email = hasil["email"]
                success_msg = f"Akun {hasil['nama']} berhasil dibuat! Silakan Sign In."
            else:
                active_tab = "signup"
                error_msg = hasil
        else:
            identifier = request.form.get("identifier", "").strip()
            password = request.form.get("password", "").strip()
            user = db.autentikasi_pengguna(identifier, password)

            if user:
                session["user_login"] = user["nama"]
                session["user_peran"] = user["peran"]
                return redirect(url_for("beranda.index"))
            else:
                active_tab = "signin"
                prefill_email = identifier
                error_msg = "Email/username atau kata sandi salah."

    return render_template_string(
        GATE_LOGIN_HTML,
        active_tab=active_tab,
        error_msg=error_msg,
        success_msg=success_msg,
        prefill_email=prefill_email,
    )


@login_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login.login"))