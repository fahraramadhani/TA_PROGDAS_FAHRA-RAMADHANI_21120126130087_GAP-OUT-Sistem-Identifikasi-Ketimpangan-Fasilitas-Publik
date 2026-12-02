from flask import Blueprint, request, redirect, url_for, session
from database import db
from layout import render_page

login_bp = Blueprint("login", __name__)

LOGIN_HTML = """
<style>
    .auth-wrap {
        max-width: 460px;
        margin: 12px auto;
    }
    .auth-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #0066CC;
        border-radius: 12px;
        padding: 28px;
        box-shadow: 0 8px 24px rgba(10, 37, 64, 0.06);
    }
    .auth-header {
        text-align: center;
        margin-bottom: 20px;
    }
    .auth-header h2 {
        font-size: 22px;
        font-weight: 800;
        color: #0A2540;
        margin-bottom: 6px;
    }
    .auth-header p {
        font-size: 13px;
        color: #64748B;
        line-height: 1.5;
    }

    /* Tab Switcher Sign In / Sign Up */
    .auth-tabs {
        display: grid;
        grid-template-columns: 1fr 1fr;
        background: #F1F5F9;
        padding: 4px;
        border-radius: 8px;
        margin-bottom: 20px;
        border: 1px solid #E2E8F0;
    }
    .auth-tab-btn {
        border: none;
        background: transparent;
        padding: 9px 12px;
        font-size: 13px;
        font-weight: 700;
        color: #475569;
        border-radius: 6px;
        cursor: pointer;
        transition: 0.2s;
    }
    .auth-tab-btn.active {
        background: #FFFFFF;
        color: #0066CC;
        box-shadow: 0 2px 6px rgba(10, 37, 64, 0.08);
    }

    .alert-error {
        background: #FEF2F2;
        border: 1px solid #FECACA;
        color: #991B1B;
        padding: 10px 14px;
        border-radius: 8px;
        font-size: 13px;
        margin-bottom: 16px;
    }
    .demo-box {
        margin-top: 18px;
        padding: 12px 14px;
        background: #F8FAFC;
        border: 1px dashed #CBD5E1;
        border-radius: 8px;
        font-size: 12px;
        color: #475569;
        line-height: 1.6;
    }
    .auth-switch-note {
        text-align: center;
        margin-top: 16px;
        font-size: 13px;
        color: #475569;
    }
    .auth-switch-note a {
        color: #0066CC;
        font-weight: 700;
        text-decoration: none;
        cursor: pointer;
    }
    .auth-switch-note a:hover {
        text-decoration: underline;
    }
</style>

<section class="container bg-soft">
    <div class="auth-wrap">
        <div class="auth-card">
            <div class="auth-header">
                <h2>Akses Akun <span style="color:#0066CC;">GAP-OUT</span></h2>
                <p>Masuk atau daftar akun untuk mengirimkan laporan, memantau tiket, dan memperbarui progres penanganan fasilitas publik.</p>
            </div>

            <!-- Pilihan Mode Sign In / Sign Up -->
            <div class="auth-tabs">
                <button type="button" id="btnTabSignin" class="auth-tab-btn {% if active_tab != 'signup' %}active{% endif %}" onclick="gantiMode('signin')">
                    Sign In
                </button>
                <button type="button" id="btnTabSignup" class="auth-tab-btn {% if active_tab == 'signup' %}active{% endif %}" onclick="gantiMode('signup')">
                    Sign Up
                </button>
            </div>

            {% if error_msg %}
            <div class="alert-error">{{ error_msg }}</div>
            {% endif %}

            <!-- FORM SIGN IN (LOGIN) -->
            <div id="panelSignin" style="display: {% if active_tab != 'signup' %}block{% else %}none{% endif %};">
                <form action="/login" method="POST">
                    <input type="hidden" name="action" value="signin">
                    <div class="form-grp">
                        <label>Email atau Username</label>
                        <input type="text" name="identifier" placeholder="Masukkan email atau username Anda" required>
                    </div>
                    <div class="form-grp">
                        <label>Kata Sandi</label>
                        <input type="password" name="password" placeholder="Masukkan kata sandi" required>
                    </div>
                    <button type="submit" class="btn-primary" style="width:100%; padding:11px; margin-top:4px;">Sign In</button>
                </form>

                <div class="auth-switch-note">
                    Belum memiliki akun? <a onclick="gantiMode('signup')">Sign Up sekarang</a>
                </div>

                <div class="demo-box">
                    <strong style="color:#0A2540;">Akun Uji Coba Tersedia:</strong><br>
                    Email: <code>warga@gapout.id</code> • Sandi: <code>12345</code><br>
                    Email: <code>kurator@gapout.id</code> • Sandi: <code>12345</code>
                </div>
            </div>

            <!-- FORM SIGN UP (DAFTAR AKUN BARU) -->
            <div id="panelSignup" style="display: {% if active_tab == 'signup' %}block{% else %}none{% endif %};">
                <form action="/login" method="POST">
                    <input type="hidden" name="action" value="signup">
                    <div class="form-grp">
                        <label>Nama Lengkap</label>
                        <input type="text" name="nama" placeholder="Contoh: Rina Kartika" required>
                    </div>
                    <div class="form-grp">
                        <label>Username</label>
                        <input type="text" name="username" placeholder="Contoh: rinakartika" required>
                    </div>
                    <div class="form-grp">
                        <label>Alamat Email</label>
                        <input type="email" name="email" placeholder="Contoh: rina@email.com" required>
                    </div>
                    <div class="form-grp">
                        <label>Peran / Afiliasi</label>
                        <select name="peran">
                            <option value="Masyarakat / Pelapor">Masyarakat / Pelapor</option>
                            <option value="Komunitas / Relawan">Komunitas / Relawan</option>
                            <option value="Peneliti / Akademisi">Peneliti / Akademisi</option>
                            <option value="Perangkat Wilayah / Instansi">Perangkat Wilayah / Instansi</option>
                        </select>
                    </div>
                    <div class="form-grp">
                        <label>Kata Sandi</label>
                        <input type="password" name="password" minlength="4" placeholder="Minimal 4 karakter" required>
                    </div>
                    <button type="submit" class="btn-primary" style="width:100%; padding:11px; margin-top:4px;">Sign Up</button>
                </form>

                <div class="auth-switch-note">
                    Sudah memiliki akun? <a onclick="gantiMode('signin')">Sign In di sini</a>
                </div>
            </div>
        </div>
    </div>
</section>

<script>
function gantiMode(mode) {
    const panelSignin = document.getElementById("panelSignin");
    const panelSignup = document.getElementById("panelSignup");
    const btnSignin = document.getElementById("btnTabSignin");
    const btnSignup = document.getElementById("btnTabSignup");

    if (mode === "signup") {
        panelSignin.style.display = "none";
        panelSignup.style.display = "block";
        btnSignin.classList.remove("active");
        btnSignup.classList.add("active");
    } else {
        panelSignup.style.display = "none";
        panelSignin.style.display = "block";
        btnSignup.classList.remove("active");
        btnSignin.classList.add("active");
    }
}
</script>
"""

@login_bp.route("/login", methods=["GET", "POST"])
def login():
    error_msg = None
    active_tab = request.args.get("tab", "signin")

    if request.method == "POST":
        action = request.form.get("action", "signin")

        if action == "signup":
            active_tab = "signup"
            nama = request.form.get("nama", "").strip()
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "").strip()
            peran = request.form.get("peran", "Masyarakat / Pelapor").strip()

            sukses, hasil = db.registrasi_pengguna(nama, username, email, password, peran)
            if sukses:
                session["user_login"] = hasil["nama"]
                session["user_peran"] = hasil["peran"]
                return redirect(url_for("beranda.index"))
            else:
                error_msg = hasil

        else:
            active_tab = "signin"
            identifier = request.form.get("identifier", "").strip()
            password = request.form.get("password", "").strip()

            user = db.autentikasi_pengguna(identifier, password)
            if user:
                session["user_login"] = user["nama"]
                session["user_peran"] = user["peran"]
                return redirect(url_for("beranda.index"))
            else:
                error_msg = "Email/username atau kata sandi tidak sesuai."

    return render_page(
        LOGIN_HTML,
        "login",
        error_msg=error_msg,
        active_tab=active_tab,
    )

@login_bp.route("/logout")
def logout():
    session.pop("user_login", None)
    session.pop("user_peran", None)
    return redirect(url_for("beranda.index"))