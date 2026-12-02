from flask import Blueprint
from database import db
from layout import render_page

insight_bp = Blueprint("insight", __name__)

INSIGHT_HTML = """
<style>
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 16px;
        margin-bottom: 24px;
    }
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #0066CC;
        border-radius: 10px;
        padding: 16px 18px;
        text-decoration: none;
        color: inherit;
        display: block;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 18px rgba(10, 37, 64, 0.07);
    }
    .kpi-label {
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #64748B;
        margin-bottom: 6px;
    }
    .kpi-value {
        font-size: 24px;
        font-weight: 800;
        color: #0A2540;
    }
    .kpi-sub {
        font-size: 12px;
        color: #0066CC;
        margin-top: 4px;
        font-weight: 600;
    }

    .chart-grid {
        display: grid;
        grid-template-columns: 1.45fr 1fr;
        gap: 24px;
        margin-bottom: 28px;
    }
    @media (max-width: 960px) {
        .chart-grid { grid-template-columns: 1fr; }
    }
    .chart-hint {
        font-size: 11px;
        color: #0284C7;
        background: #EFF6FF;
        border: 1px solid #BFDBFE;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
    }

    .sektor-list {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
        gap: 16px;
    }
    .sektor-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 16px 18px;
        text-decoration: none;
        color: inherit;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        transition: border-color 0.2s, transform 0.2s, box-shadow 0.2s;
    }
    .sektor-card:hover {
        border-color: #0066CC;
        transform: translateY(-3px);
        box-shadow: 0 8px 18px rgba(0, 102, 204, 0.08);
    }
    .prog-track {
        width: 100%;
        height: 7px;
        background: #E2E8F0;
        border-radius: 4px;
        overflow: hidden;
        margin: 10px 0 8px;
    }
    .prog-fill {
        height: 100%;
        background: #0066CC;
        border-radius: 4px;
    }
</style>

<section class="container bg-soft">
    <div style="text-align:center; margin-bottom:26px;">
        <h2 class="sec-title">Data <span>Insight</span></h2>
        <p style="color:#64748B; font-size:14px;">Klik batang grafik, diagram lingkaran, atau kartu sektor di bawah untuk membuka laporan ketimpangan pada sektor terkait.</p>
    </div>

    <!-- RINGKASAN INDIKATOR UTAMA -->
    <div class="kpi-grid">
        <a href="/database" class="kpi-card" style="border-top-color:#0A2540;">
            <div class="kpi-label">Total Laporan Terverifikasi</div>
            <div class="kpi-value">{{ total_laporan }} Tiket</div>
            <div class="kpi-sub">Lihat seluruh database →</div>
        </a>
        <div class="kpi-card" style="border-top-color:#0066CC;">
            <div class="kpi-label">Rata-Rata Urgensi Nasional</div>
            <div class="kpi-value">{{ rata_nasional }} / 10</div>
            <div class="kpi-sub" style="color:#475569;">Skala penilaian lapangan</div>
        </div>
        <a href="/database?topik={{ sektor_kritis.nama | urlencode }}" class="kpi-card" style="border-top-color:#0284C7;">
            <div class="kpi-label">Sektor Paling Kritis</div>
            <div class="kpi-value" style="font-size:19px;">{{ sektor_kritis.nama }}</div>
            <div class="kpi-sub">Skor {{ sektor_kritis.rata_urgensi }}/10 • Buka laporan →</div>
        </a>
        <a href="/database?prioritas=Prioritas+Tinggi" class="kpi-card" style="border-top-color:#38BDF8;">
            <div class="kpi-label">Kasus Prioritas Tinggi</div>
            <div class="kpi-value">{{ total_tinggi }} Laporan</div>
            <div class="kpi-sub">Urgensi skala 8–10 →</div>
        </a>
    </div>

    <!-- DUA GRAFIK INTERAKTIF -->
    <div class="chart-grid">
        <div class="card">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:14px; flex-wrap:wrap;">
                <h3 style="font-size:15px; color:#0A2540;">Indeks Urgensi Rata-Rata per Kategori</h3>
                <span class="chart-hint">Klik batang untuk lihat laporan</span>
            </div>
            <canvas id="insightBarChart" height="150"></canvas>
        </div>
        <div class="card">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:14px; flex-wrap:wrap;">
                <h3 style="font-size:15px; color:#0A2540;">Proporsi Sebaran Skor Ketimpangan</h3>
                <span class="chart-hint">Klik area untuk lihat laporan</span>
            </div>
            <canvas id="insightDoughnutChart" height="150"></canvas>
        </div>
    </div>

    <!-- RINCIAN LAPORAN PER SEKTOR (DAPAT DIKLIK) -->
    <div class="sec-head">
        <div>
            <h3 class="sec-title" style="font-size:19px;">Rincian Ketimpangan <span>per Sektor</span></h3>
            <span style="font-size:12px; color:#64748B;">Pilih sektor fasilitas publik untuk menelusuri daftar laporan terverifikasi</span>
        </div>
        <a href="/database" class="btn-outline">Semua Laporan →</a>
    </div>

    <div class="sektor-list">
        {% for s in ringkasan_sektor %}
        <a href="/database?topik={{ s.nama | urlencode }}" class="sektor-card">
            <div>
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                    <span style="font-size:11px; font-weight:800; color:#0284C7; letter-spacing:0.6px;">SEKTOR {{ s.nomor }}</span>
                    <span class="badge {% if s.rata_urgensi >= 8 %}b-tinggi{% elif s.rata_urgensi >= 5 %}b-sedang{% else %}b-rendah{% endif %}">
                        Urgensi {{ s.rata_urgensi }}/10
                    </span>
                </div>
                <h4 style="font-size:16px; color:#0A2540; margin-bottom:4px;">{{ s.nama }}</h4>
                <p style="font-size:12px; color:#64748B; line-height:1.5;">{{ s.deskripsi }}</p>
            </div>

            <div>
                <div class="prog-track">
                    <div class="prog-fill" style="width: {{ (s.rata_urgensi * 10)|int }}%;"></div>
                </div>
                <div style="display:flex; justify-content:space-between; align-items:center; font-size:12px;">
                    <span style="color:#475569;"><strong>{{ s.jumlah }}</strong> laporan terverifikasi</span>
                    <span style="color:#0066CC; font-weight:700;">Buka Laporan →</span>
                </div>
            </div>
        </a>
        {% endfor %}
    </div>
</section>

<script>
const labels = {{ chart_labels | tojson }};
const values = {{ chart_values | tojson }};
const palette = [
    '#0A2540', '#0066CC', '#0284C7', '#38BDF8', '#0F3A68',
    '#0369A1', '#1D4ED8', '#2563EB', '#0EA5E9', '#60A5FA'
];

function bukaLaporanTopik(idx) {
    const topik = labels[idx];
    if (topik) {
        window.location.href = '/database?topik=' + encodeURIComponent(topik);
    }
}

new Chart(document.getElementById('insightBarChart'), {
    type: 'bar',
    data: {
        labels: labels,
        datasets: [{
            label: 'Skor Rata-rata',
            data: values,
            backgroundColor: palette,
            borderRadius: 6
        }]
    },
    options: {
        animation: { duration: 1000 },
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
                bukaLaporanTopik(elements[0].index);
            }
        }
    }
});

new Chart(document.getElementById('insightDoughnutChart'), {
    type: 'doughnut',
    data: {
        labels: labels,
        datasets: [{
            data: values,
            backgroundColor: palette
        }]
    },
    options: {
        animation: { duration: 1200 },
        plugins: {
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
                bukaLaporanTopik(elements[0].index);
            }
        }
    }
});
</script>
"""

@insight_bp.route("/insight")
def insight():
    labels, values = db.hitung_statistik_grafik()
    ringkasan_sektor = db.ringkasan_per_topik()
    total_laporan = len(db.dataset)
    rata_nasional = round(sum(x.urgensi for x in db.dataset) / total_laporan, 1) if total_laporan else 0.0
    total_tinggi = sum(1 for x in db.dataset if x.urgensi >= 8)
    sektor_kritis = max(ringkasan_sektor, key=lambda s: s["rata_urgensi"]) if ringkasan_sektor else {"nama": "-", "rata_urgensi": 0}

    return render_page(
        INSIGHT_HTML,
        "insight",
        chart_labels=labels,
        chart_values=values,
        ringkasan_sektor=ringkasan_sektor,
        total_laporan=total_laporan,
        rata_nasional=rata_nasional,
        total_tinggi=total_tinggi,
        sektor_kritis=sektor_kritis,
    )