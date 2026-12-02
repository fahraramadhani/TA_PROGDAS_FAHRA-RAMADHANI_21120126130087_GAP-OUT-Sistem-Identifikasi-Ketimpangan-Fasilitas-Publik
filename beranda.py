from flask import Blueprint
from database import db, DAFTAR_TOPIK
from layout import render_page

beranda_bp = Blueprint("beranda", __name__)

HOME_HTML = """
<style>
    .typing-wrap {
        font-weight: 700;
        color: #0A2540;
        font-size: 16px;
        min-height: 24px;
        display: inline-block;
    }
    .typing-cursor {
        display: inline-block;
        width: 2px;
        height: 18px;
        background-color: #0066CC;
        margin-left: 3px;
        vertical-align: middle;
        animation: blinkCursor 0.75s infinite;
    }
    @keyframes blinkCursor {
        0%, 49% { opacity: 1; }
        50%, 100% { opacity: 0; }
    }

    .info-pill {
        background: #0066CC;
        color: #FFFFFF;
        font-size: 10px;
        font-weight: 800;
        padding: 2px 7px;
        border-radius: 4px;
        letter-spacing: 0.5px;
        margin-right: 6px;
    }

    .topik-controls {
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .slide-btn {
        width: 34px;
        height: 34px;
        border-radius: 50%;
        border: 1px solid #BFDBFE;
        background: #FFFFFF;
        color: #0066CC;
        font-size: 18px;
        font-weight: 800;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: 0.2s;
    }
    .slide-btn:hover {
        background: #0066CC;
        color: #FFFFFF;
    }
    .topik-slider {
        display: flex;
        gap: 18px;
        overflow-x: auto;
        scroll-behavior: smooth;
        padding: 6px 2px 14px;
        cursor: grab;
        scrollbar-width: thin;
        scrollbar-color: #93C5FD #EFF6FF;
    }
    .topik-slider:active {
        cursor: grabbing;
    }
    .topik-slider::-webkit-scrollbar {
        height: 6px;
    }
    .topik-slider::-webkit-scrollbar-track {
        background: #EFF6FF;
        border-radius: 10px;
    }
    .topik-slider::-webkit-scrollbar-thumb {
        background: #93C5FD;
        border-radius: 10px;
    }
    .topik-item {
        min-width: 265px;
        max-width: 265px;
        flex: 0 0 auto;
        text-decoration: none;
        color: inherit;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
        user-select: none;
    }
    .topik-item:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 18px rgba(0, 102, 204, 0.1);
    }
    .topik-kicker {
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 0.8px;
        color: #0284C7;
        text-transform: uppercase;
        margin-bottom: 4px;
    }

    .laporan-scroll-box {
        max-height: 255px;
        overflow-y: auto;
        padding: 10px 18px;
        scrollbar-width: thin;
        scrollbar-color: #0284C7 #F1F5F9;
    }
    .laporan-scroll-box::-webkit-scrollbar {
        width: 6px;
    }
    .laporan-scroll-box::-webkit-scrollbar-track {
        background: #F1F5F9;
    }
    .laporan-scroll-box::-webkit-scrollbar-thumb {
        background: #0284C7;
        border-radius: 10px;
    }
</style>

<!-- 1. HERO SECTION -->
<section class="container bg-soft" style="display:grid; grid-template-columns:1.25fr 1fr; gap:36px; align-items:center;">
    <div>
        <h1 style="font-size:36px; font-weight:800; line-height:1.2;">Mau Lapor Apa <span style="color:#0066CC;">Hari Ini ?</span></h1>
        <div style="margin:12px 0 20px; color:#475569; font-size:15px; line-height:1.6;">
            <div class="typing-wrap"><span id="typedText"></span><span class="typing-cursor"></span></div><br>
            <span>Sampaikan laporan ketimpangan dan pantau pemerataan fasilitas publik wilayah secara terintegrasi.</span>
        </div>

        <form action="/laporkan" method="GET" style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:18px;">
            <input type="text" placeholder="Ketik wilayah atau fasilitas yang ingin dilaporkan..." style="flex:1; min-width:210px; padding:11px 14px; border:1px solid #CBD5E1; border-radius:6px; background:#FFF;">
            <button type="submit" class="btn-primary">Buat Laporan</button>
            <a href="/database" class="btn-outline" style="padding:11px 16px;">Cari Data</a>
        </form>

        <div style="background:#EFF6FF; border:1px solid #93C5FD; border-radius:8px; padding:12px 16px; font-size:13px; color:#1E3A8A; margin-bottom:18px; display:flex; justify-content:space-between; align-items:center; gap:10px;">
            {% if total_antrean > 0 %}
                <span><span class="info-pill">INFO</span>Terdapat <strong>{{ total_antrean }} laporan baru</strong> dalam antrean kurasi ({{ antrean_pertama.tiket }} — {{ antrean_pertama.wilayah }}).</span>
                {% if user_login %}
                <form action="/verifikasi" method="POST">
                    <input type="hidden" name="next" value="/">
                    <button type="submit" class="btn-primary" style="padding:6px 12px; font-size:12px;">Verifikasi</button>
                </form>
                {% else %}
                <a href="/laporkan" style="color:#0066CC; font-weight:700; white-space:nowrap; text-decoration:none;">Pantau Tiket →</a>
                {% endif %}
            {% else %}
                <span><span class="info-pill">INFO</span>Saat ini sedang dilakukan kurasi dataset pada Portal GAP-OUT. Bila menemukan ketimpangan fasilitas silakan <a href="/laporkan" style="color:#0066CC; font-weight:700;">laporkan di sini →</a></span>
            {% endif %}
        </div>

        <div class="card" style="text-align:center;">
            <div style="font-size:28px; font-weight:800; color:#0A2540;">{{ total_laporan }}+</div>
            <div style="font-size:12px; font-weight:700; color:#64748B;">Laporan Terverifikasi</div>
            <div style="display:grid; grid-template-columns:repeat(3,1fr); margin-top:14px; padding-top:14px; border-top:1px solid #F1F5F9;">
                <div><strong>{{ daftar_topik|length }}</strong><div style="width:28px;height:3px;background:#0A2540;margin:4px auto;"></div><span style="font-size:11px;color:#64748B;">Topik Fasilitas</span></div>
                <div><strong>{{ total_tinggi }}</strong><div style="width:28px;height:3px;background:#0066CC;margin:4px auto;"></div><span style="font-size:11px;color:#64748B;">Prioritas Tinggi</span></div>
                <div><strong>{{ total_antrean }}</strong><div style="width:28px;height:3px;background:#38BDF8;margin:4px auto;"></div><span style="font-size:11px;color:#64748B;">Antrean Kurasi</span></div>
            </div>
        </div>
    </div>

    <div>
        <svg class="motion-svg" viewBox="0 0 420 310">
            <circle cx="210" cy="155" r="130" fill="#EFF6FF"/>
            <rect x="95" y="55" width="230" height="175" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
            <rect x="95" y="55" width="230" height="22" rx="6" fill="#0A2540"/>
            <rect class="anim-bar-1" x="125" y="125" width="24" height="85" rx="3" fill="#0A2540"/>
            <rect class="anim-bar-2" x="165" y="100" width="24" height="110" rx="3" fill="#0066CC"/>
            <rect class="anim-bar-3" x="205" y="135" width="24" height="75" rx="3" fill="#0284C7"/>
            <rect class="anim-bar-1" x="245" y="95" width="24" height="115" rx="3" fill="#38BDF8"/>
            <rect class="anim-bar-2" x="285" y="115" width="24" height="95" rx="3" fill="#0066CC"/>
            <rect x="35" y="105" width="85" height="75" rx="6" fill="#FFFFFF" stroke="#93C5FD" stroke-width="2"/>
            <circle cx="77" cy="142" r="22" fill="#DBEAFE"/>
            <path d="M77,142 L77,120 A22,22 0 0,1 98,148 Z" fill="#0066CC"/>
            <rect x="295" y="125" width="90" height="72" rx="6" fill="#FFFFFF" stroke="#93C5FD" stroke-width="2"/>
            <polyline points="310,178 332,155 352,165 372,140" fill="none" stroke="#0284C7" stroke-width="3"/>
            <circle cx="372" cy="140" r="4" fill="#0A2540"/>
        </svg>
    </div>
</section>

<!-- 2. DATA INSIGHT -->
<section class="container">
    <div class="sec-head">
        <div>
            <h2 class="sec-title">Data <span>Insight</span></h2>
            <span style="font-size:12px; color:#64748B;">Klik salah satu batang grafik untuk membuka laporan ketimpangan pada sektor tersebut</span>
        </div>
        <a href="/insight" class="btn-outline">Lihat Semua →</a>
    </div>
    <div class="card">
        <canvas id="homeChart" height="80"></canvas>
    </div>
</section>

<!-- 3. TOPIK DATA (10 SEKTOR DINAMIS) -->
<section id="sectionTopik" class="container bg-soft">
    <div class="sec-head">
        <div>
            <h2 class="sec-title">Topik <span>Data</span></h2>
            <span style="font-size:12px; color:#64748B;">Bergeser otomatis atau gunakan tombol navigasi untuk menjelajahi {{ daftar_topik|length }} kategori fasilitas publik</span>
        </div>
        <div class="topik-controls">
            <button type="button" class="slide-btn" onclick="geserTopik(-283)" title="Geser Kiri">‹</button>
            <button type="button" class="slide-btn" onclick="geserTopik(283)" title="Geser Kanan">›</button>
            <a href="/database" class="btn-outline" style="margin-left:6px;">Semua Database →</a>
        </div>
    </div>

    <div id="topikSlider" class="topik-slider">
        {% set border_colors = ['#0A2540', '#0066CC', '#0284C7', '#38BDF8', '#0F3A68'] %}
        {% for t in daftar_topik %}
        <a href="/database?topik={{ t.nama | urlencode }}" class="card topik-item" style="border-top:4px solid {{ border_colors[loop.index0 % border_colors|length] }};">
            <div class="topik-kicker">Sektor {{ "%02d"|format(loop.index) }}</div>
            <h3 style="font-size:16px; margin-bottom:6px; color:#0A2540;">{{ t.nama }}</h3>
            <p style="font-size:13px; color:#64748B;">{{ t.deskripsi }}</p>
        </a>
        {% endfor %}
    </div>
</section>

<!-- 4. LAPORAN HARI INI -->
<section class="container">
    <div class="sec-head">
        <h2 class="sec-title">Laporan <span>Hari Ini</span></h2>
        <a href="/database" class="btn-outline">Lihat Semua →</a>
    </div>
    <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(320px, 1fr)); gap:22px;">
        <div class="card" style="padding:0; overflow:hidden;">
            <div style="background:#0A2540; color:#FFF; padding:12px 18px; font-weight:700; font-size:14px; display:flex; justify-content:space-between; align-items:center;">
                <span>Urgensi Tertinggi (Prioritas)</span>
                <span style="font-size:11px; font-weight:400; color:#93C5FD;">Gulir daftar</span>
            </div>
            <div class="laporan-scroll-box">
                {% for item in populer_list %}
                <div style="padding:11px 0; border-bottom:1px solid #F1F5F9;">
                    <div style="font-weight:700; font-size:14px; color:#0066CC;">{{ item.wilayah }} — {{ item.topik }}</div>
                    <div style="font-size:12px; color:#475569; margin:4px 0;">{{ item.deskripsi }}</div>
                    <span class="badge b-tinggi">Urgensi {{ item.urgensi }}/10</span>
                </div>
                {% endfor %}
            </div>
        </div>

        <div class="card" style="padding:0; overflow:hidden;">
            <div style="background:#0066CC; color:#FFF; padding:12px 18px; font-weight:700; font-size:14px; display:flex; justify-content:space-between; align-items:center;">
                <span>Laporan Terbaru Terverifikasi</span>
                <span style="font-size:11px; font-weight:400; color:#DBEAFE;">Gulir daftar</span>
            </div>
            <div class="laporan-scroll-box">
                {% for item in terbaru_list %}
                <div style="padding:11px 0; border-bottom:1px solid #F1F5F9;">
                    <div style="font-weight:700; font-size:14px; color:#0A2540;">[{{ item.tiket }}] {{ item.wilayah }}</div>
                    <div style="font-size:12px; color:#475569; margin:4px 0;">{{ item.deskripsi }}</div>
                    <span class="badge b-rendah">{{ item.topik }} • {{ item.tanggal }}</span>
                </div>
                {% endfor %}
            </div>
        </div>
    </div>
</section>

<script>
document.addEventListener("DOMContentLoaded", function() {
    const teks = "Mudah, Cepat, dan Akurat.";
    const target = document.getElementById("typedText");
    let idx = 0;

    function ketikHuruf() {
        if (idx < teks.length) {
            target.textContent += teks.charAt(idx);
            idx++;
            setTimeout(ketikHuruf, 65);
        }
    }
    ketikHuruf();
});

const slider = document.getElementById("topikSlider");
let autoSlideTimer = null;
let isPaused = false;

function geserTopik(jarak, resetTimer = true) {
    if (!slider) return;
    const maxScroll = slider.scrollWidth - slider.clientWidth;
    if (jarak > 0 && slider.scrollLeft >= maxScroll - 10) {
        slider.scrollTo({ left: 0, behavior: "smooth" });
    } else if (jarak < 0 && slider.scrollLeft <= 10) {
        slider.scrollTo({ left: maxScroll, behavior: "smooth" });
    } else {
        slider.scrollBy({ left: jarak, behavior: "smooth" });
    }
    if (resetTimer) {
        mulaiAutoSlide();
    }
}

function mulaiAutoSlide() {
    clearInterval(autoSlideTimer);
    autoSlideTimer = setInterval(() => {
        if (!isPaused) {
            geserTopik(283, false);
        }
    }, 2500);
}

const topikSection = document.getElementById("sectionTopik");
let sudahDipicuScroll = false;
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            if (!sudahDipicuScroll) {
                sudahDipicuScroll = true;
                setTimeout(() => geserTopik(283, false), 450);
            }
            mulaiAutoSlide();
        }
    });
}, { threshold: 0.2 });

if (topikSection) {
    observer.observe(topikSection);
}

slider.addEventListener("mouseenter", () => { isPaused = true; });
slider.addEventListener("mouseleave", () => { isPaused = false; });

let isDown = false, startX, scrollLeft;
slider.addEventListener("mousedown", (e) => {
    isDown = true;
    isPaused = true;
    startX = e.pageX - slider.offsetLeft;
    scrollLeft = slider.scrollLeft;
});
slider.addEventListener("mouseup", () => {
    isDown = false;
    isPaused = false;
});
slider.addEventListener("mousemove", (e) => {
    if (!isDown) return;
    e.preventDefault();
    const x = e.pageX - slider.offsetLeft;
    const walk = (x - startX) * 1.5;
    slider.scrollLeft = scrollLeft - walk;
});

const homeLabels = {{ chart_labels | tojson }};
new Chart(document.getElementById('homeChart'), {
    type: 'bar',
    data: {
        labels: homeLabels,
        datasets: [{
            label: 'Rata-rata Urgensi Ketimpangan',
            data: {{ chart_values | tojson }},
            backgroundColor: [
                '#0A2540', '#0066CC', '#0284C7', '#38BDF8', '#0F3A68',
                '#0369A1', '#1D4ED8', '#2563EB', '#0EA5E9', '#60A5FA'
            ],
            borderRadius: 6,
            barThickness: 34
        }]
    },
    options: {
        responsive: true,
        animation: { duration: 1200, easing: 'easeOutQuart' },
        scales: { y: { beginAtZero: true, max: 10 } },
        plugins: {
            legend: { display: false },
            tooltip: {
                callbacks: {
                    afterLabel: () => 'Klik untuk melihat laporan sektor ini'
                }
            }
        },
        onHover: (event, elements) => {
            event.native.target.style.cursor = elements.length ? 'pointer' : 'default';
        },
        onClick: (event, elements) => {
            if (elements.length > 0) {
                const topik = homeLabels[elements[0].index];
                window.location.href = '/database?topik=' + encodeURIComponent(topik);
            }
        }
    }
});
</script>
"""

@beranda_bp.route("/")
def index():
    labels, values = db.hitung_statistik_grafik()
    total_tinggi = sum(1 for x in db.dataset if x.urgensi >= 8)
    populer_list = sorted(db.dataset, key=lambda x: x.urgensi, reverse=True)
    terbaru_list = list(db.dataset)

    return render_page(
        HOME_HTML,
        "beranda",
        daftar_topik=DAFTAR_TOPIK,
        total_laporan=len(db.dataset),
        total_tinggi=total_tinggi,
        total_antrean=len(db.antrean_verifikasi),
        antrean_pertama=db.antrean_verifikasi[0] if db.antrean_verifikasi else None,
        populer_list=populer_list,
        terbaru_list=terbaru_list,
        chart_labels=labels,
        chart_values=values,
    )