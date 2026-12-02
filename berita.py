from datetime import datetime
from flask import Blueprint, request, session
from database import DAFTAR_TOPIK
from layout import render_page

berita_bp = Blueprint("berita", __name__)

DAFTAR_BERITA = [
    {
        "id": "BR-01",
        "unggulan": True,
        "kategori": "Kesehatan & Sanitasi",
        "tanggal": "01 Des 2026",
        "wilayah": "Kawasan Timur & Kepulauan Indonesia",
        "topik": "Kesehatan",
        "sumber": "Kajian Pemerataan Layanan Dasar 2026",
        "judul": "Disparitas Tenaga Medis: Rasio Dokter di Wilayah Kepulauan Masih Jauh di Bawah Pulau Jawa",
        "ringkasan": "Ratusan puskesmas pembantu di pulau-pulau terluar masih beroperasi tanpa dokter tetap dan minim peralatan darurat, memaksa warga menempuh jalur laut berjam-jam untuk berobat.",
        "poin_inti": [
            "Ketimpangan Sebaran: Lebih dari 60% tenaga dokter spesialis dan fasilitas rujukan masih terpusat di kota besar Pulau Jawa.",
            "Dampak Warga: Pasien darurat di wilayah kepulauan menghadapi risiko keterlambatan penanganan akibat keterbatasan ambulans laut.",
            "Kebutuhan Mendesak: Penempatan tenaga medis berbasis insentif wilayah 3T dan pemenuhan alat kesehatan dasar."
        ],
    },
    {
        "id": "BR-02",
        "unggulan": False,
        "kategori": "Pendidikan & Digital",
        "tanggal": "30 Nov 2026",
        "wilayah": "Papua Pegunungan & Nusa Tenggara Timur",
        "topik": "Telekomunikasi & Digital",
        "sumber": "Laporan Kesenjangan Infrastruktur Digital",
        "judul": "Ribuan Sekolah Wilayah 3T Belum Terjangkau Internet Stabil untuk Pembelajaran Digital",
        "ringkasan": "Ketiadaan menara pemancar sinyal dan pasokan listrik yang terbatas membuat sekolah di daerah pegunungan dan perbatasan tertinggal dalam akses literasi digital serta ujian berbasis komputer.",
        "poin_inti": [
            "Blank Spot Wilayah: Ratusan desa pedalaman masih bergantung pada satu titik sinyal di pusat kecamatan.",
            "Hambatan Pendidikan: Guru dan siswa kesulitan mengakses bahan ajar daring maupun pelaporan administrasi sekolah.",
            "Solusi Prioritas: Pembangunan menara BTS bertenaga surya untuk fasilitas pendidikan dan layanan publik."
        ],
    },
    {
        "id": "BR-03",
        "unggulan": False,
        "kategori": "Kesehatan & Sanitasi",
        "tanggal": "29 Nov 2026",
        "wilayah": "Pesisir Utara Jawa & Pulau-Pulau Kecil",
        "topik": "Air & Sanitasi",
        "sumber": "Pemetaan Akses Air Bersih Nasional",
        "judul": "Krisis Air Bersih Pesisir: Warga Bergantung pada Air Tadahan dan Pasokan Tangki Mingguan",
        "ringkasan": "Intrusi air laut dan minimnya jaringan perpipaan air minum menyebabkan masyarakat pesisir harus membeli air bersih dengan biaya tinggi setiap minggunya.",
        "poin_inti": [
            "Beban Ekonomi: Rumah tangga berpenghasilan rendah menghabiskan hingga 18% pengeluaran bulanan hanya untuk membeli air bersih.",
            "Risiko Sanitasi: Keterbatasan air layak meningkatkan kerentanan penyakit berbasis lingkungan pada anak-anak.",
            "Arah Pemerataan: Perluasan jaringan pipa distribusi air bersih dan instalasi penyaringan air payau."
        ],
    },
    {
        "id": "BR-04",
        "unggulan": False,
        "kategori": "Infrastruktur & Akses",
        "tanggal": "28 Nov 2026",
        "wilayah": "Pedalaman Kalimantan & Sumatera",
        "topik": "Infrastruktur",
        "sumber": "Observasi Konektivitas Antarwilayah",
        "judul": "Jalan Penghubung Antardesa Rusak Berat, Distribusi Pangan dan Akses Pendidikan Terhambat",
        "ringkasan": "Ruas jalan tanah yang berubah menjadi lumpur saat musim hujan memutus mobilitas warga desa menuju pasar, puskesmas, dan sekolah menengah.",
        "poin_inti": [
            "Isolasi Musiman: Kendaraan roda empat tidak dapat melintas ketika curah hujan tinggi melanda wilayah perbukitan.",
            "Kerugian Ekonomi: Harga jual hasil pertanian warga turun karena biaya angkut logistik melonjak tajam.",
            "Kebutuhan Infrastruktur: Pengerasan badan jalan penghubung dan pembangunan jembatan penyeberangan permanen."
        ],
    },
    {
        "id": "BR-05",
        "unggulan": False,
        "kategori": "Riset & Data",
        "tanggal": "27 Nov 2026",
        "wilayah": "Nasional • 10 Sektor Fasilitas Publik",
        "topik": "Kesehatan",
        "sumber": "Agregasi Dataset Terbuka GAP-OUT",
        "judul": "Indeks Ketimpangan Fasilitas Publik Menunjukkan Kesenjangan Tajam Antara Pusat Kota dan Pinggiran",
        "ringkasan": "Analisis lintas sektor menunjukkan ketimpangan tertinggi terjadi pada ketersediaan layanan kesehatan tingkat pertama, jaringan telekomunikasi, serta akses air bersih di luar pusat pemerintahan.",
        "poin_inti": [
            "Tiga Sektor Paling Timpang: Kesehatan (skor 9,0), Telekomunikasi & Digital (9,0), serta Air & Sanitasi (8,0).",
            "Pola Spasial: Kecamatan yang berjarak lebih dari 30 km dari ibu kota kabupaten cenderung memiliki kelengkapan fasilitas terendah.",
            "Urgensi Data Partisipatif: Pemetaan berbasis laporan warga membantu mendeteksi titik buta pembangunan (resource blindspot)."
        ],
    },
    {
        "id": "BR-06",
        "unggulan": False,
        "kategori": "Infrastruktur & Akses",
        "tanggal": "25 Nov 2026",
        "wilayah": "Perbatasan Kalimantan Utara & Kepulauan Maluku",
        "topik": "Energi & Listrik",
        "sumber": "Tinjauan Elektrifikasi Perdesaan",
        "judul": "Pasokan Listrik Terbatas 12 Jam per Hari Menghambat Layanan Publik dan UMKM Desa",
        "ringkasan": "Sejumlah dusun di kawasan perbatasan dan kepulauan masih mengandalkan pembangkit listrik diesel terbatas pada malam hari sehingga aktivitas produktif siang hari terhambat.",
        "poin_inti": [
            "Keterbatasan Jam Nyala: Fasilitas penyimpanan dingin untuk vaksin puskesmas dan hasil tangkapan nelayan belum optimal.",
            "Ketergantungan BBM: Operasional genset desa rentan terhenti saat distribusi bahan bakar terlambat akibat cuaca.",
            "Potensi Solusi: Pengembangan pembangkit listrik tenaga surya (PLTS) komunal terdesentralisasi."
        ],
    },
    {
        "id": "BR-07",
        "unggulan": False,
        "kategori": "Pendidikan & Digital",
        "tanggal": "23 Nov 2026",
        "wilayah": "Kawasan Perbukitan Jawa Barat & Sulawesi Tengah",
        "topik": "Pendidikan",
        "sumber": "Pemantauan Sarana Pendidikan Dasar",
        "judul": "Ruang Kelas Rusak dan Ketiadaan Perpustakaan Masih Ditemukan di Sekolah Dasar Pinggiran",
        "ringkasan": "Kesenjangan kualitas bangunan sekolah antara wilayah perkotaan dan desa terpencil berdampak langsung pada kenyamanan dan keselamatan kegiatan belajar mengajar.",
        "poin_inti": [
            "Kondisi Fisik: Atap bocor, dinding retak, dan minimnya sanitasi sekolah masih menjadi keluhan utama di daerah pinggiran.",
            "Kesenjangan Sarana: Ketersediaan ruang laboratorium, buku bacaan, dan fasilitas ramah disabilitas belum merata.",
            "Prioritas Anggaran: Rehabilitasi gedung sekolah rusak berat sebelum pengadaan fasilitas penunjang lainnya."
        ],
    },
]

BERITA_HTML = """
<style>
    .berita-wrap {
        max-width: 1140px;
        margin: auto;
    }
    .berita-top {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        flex-wrap: wrap;
        gap: 14px;
        margin-bottom: 24px;
    }
    .berita-top p {
        color: #475569;
        font-size: 14px;
        margin-top: 4px;
    }

    .headline-card {
        background: #FFFFFF;
        border: 1px solid #BFDBFE;
        border-left: 5px solid #0066CC;
        border-radius: 10px;
        padding: 24px;
        margin-bottom: 24px;
        display: grid;
        grid-template-columns: 1.4fr 1fr;
        gap: 24px;
        align-items: center;
        box-shadow: 0 4px 14px rgba(10, 37, 64, 0.04);
    }
    @media (max-width: 860px) {
        .headline-card { grid-template-columns: 1fr; }
    }
    .pill-utama {
        background: #0A2540;
        color: #FFFFFF;
        font-size: 10px;
        font-weight: 800;
        padding: 3px 9px;
        border-radius: 4px;
        letter-spacing: 0.6px;
        text-transform: uppercase;
        display: inline-block;
        margin-bottom: 10px;
    }
    .headline-summary-box {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 16px;
    }
    .headline-summary-box h4 {
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #0066CC;
        margin-bottom: 10px;
    }
    .headline-summary-box ul {
        list-style: none;
        padding: 0;
        margin: 0 0 14px 0;
    }
    .headline-summary-box li {
        font-size: 12px;
        color: #334155;
        line-height: 1.55;
        padding-left: 12px;
        position: relative;
        margin-bottom: 7px;
    }
    .headline-summary-box li::before {
        content: "";
        position: absolute;
        left: 0;
        top: 7px;
        width: 5px;
        height: 5px;
        border-radius: 50%;
        background: #0066CC;
    }

    .filter-toolbar {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 22px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
    }
    .tab-group {
        display: flex;
        gap: 6px;
        flex-wrap: wrap;
    }
    .tab-btn {
        background: #F1F5F9;
        color: #334155;
        border: 1px solid transparent;
        padding: 7px 13px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 700;
        cursor: pointer;
        transition: 0.2s;
    }
    .tab-btn:hover {
        background: #EFF6FF;
        color: #0066CC;
    }
    .tab-btn.active {
        background: #0066CC;
        color: #FFFFFF;
    }
    .search-news {
        padding: 8px 12px;
        border: 1px solid #CBD5E1;
        border-radius: 6px;
        font-size: 13px;
        min-width: 240px;
        background: #F8FAFC;
    }
    .search-news:focus {
        outline: none;
        border-color: #0066CC;
        background: #FFFFFF;
    }

    .news-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
        gap: 18px;
    }
    .news-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 20px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
    }
    .news-card:hover {
        transform: translateY(-3px);
        border-color: #93C5FD;
        box-shadow: 0 8px 20px rgba(10, 37, 64, 0.06);
    }
    .news-meta-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        margin-bottom: 10px;
    }
    .cat-tag {
        font-size: 11px;
        font-weight: 700;
        color: #0066CC;
        background: #EFF6FF;
        padding: 3px 9px;
        border-radius: 4px;
    }
    .news-date {
        font-size: 11px;
        color: #64748B;
        font-weight: 600;
    }
    .news-title {
        font-size: 16px;
        font-weight: 800;
        color: #0A2540;
        line-height: 1.4;
        margin-bottom: 8px;
    }
    .news-excerpt {
        font-size: 13px;
        color: #475569;
        line-height: 1.55;
        margin-bottom: 14px;
    }
    .news-loc {
        font-size: 11px;
        color: #334155;
        font-weight: 600;
        padding-top: 10px;
        border-top: 1px solid #F1F5F9;
        margin-bottom: 12px;
    }
    .news-actions {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
    }
    .btn-detail {
        background: #F8FAFC;
        color: #0A2540;
        border: 1px solid #CBD5E1;
        padding: 6px 12px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 700;
        cursor: pointer;
        transition: 0.2s;
    }
    .btn-detail:hover {
        border-color: #0066CC;
        color: #0066CC;
        background: #EFF6FF;
    }
    .link-sektor {
        font-size: 12px;
        font-weight: 700;
        color: #0066CC;
        text-decoration: none;
    }
    .link-sektor:hover {
        text-decoration: underline;
    }

    .modal-overlay {
        display: none;
        position: fixed;
        inset: 0;
        background: rgba(15, 23, 42, 0.55);
        z-index: 999;
        align-items: center;
        justify-content: center;
        padding: 20px;
    }
    .modal-box {
        background: #FFFFFF;
        max-width: 580px;
        width: 100%;
        border-radius: 12px;
        padding: 24px;
        border-top: 5px solid #0066CC;
        box-shadow: 0 20px 40px rgba(10, 37, 64, 0.2);
    }
    .modal-points {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 14px 16px;
        margin: 14px 0 18px;
    }
    .modal-points li {
        font-size: 13px;
        color: #1E293B;
        line-height: 1.6;
        margin-left: 16px;
        margin-bottom: 6px;
    }
</style>

<section class="container bg-soft">
    <div class="berita-wrap">
        <!-- HEADER -->
        <div class="berita-top">
            <div>
                <h2 class="sec-title">Berita & Sorotan <span>Ketimpangan</span></h2>
                <p>Liputan ringkas mengenai kesenjangan akses layanan dasar, disparitas infrastruktur wilayah, dan temuan data lapangan.</p>
            </div>
            <div style="display:flex; align-items:center; gap:10px;">
                <span id="counterBerita" class="badge b-rendah">Menampilkan {{ daftar_berita|length }} Berita</span>
                {% if user_login %}
                <button type="button" class="btn-primary" onclick="toggleFormBerita()">+ Terbitkan Berita</button>
                {% endif %}
            </div>
        </div>

        {% if rilis_sukses %}
        <div style="background:#EFF6FF; border:1px solid #38BDF8; color:#0A2540; padding:12px 16px; border-radius:8px; margin-bottom:18px; font-size:13px;">
            Artikel berita ketimpangan berhasil diterbitkan.
        </div>
        {% endif %}

        <!-- FORM TERBITKAN BERITA (UNTUK PENGGUNA YANG SIGN IN) -->
        {% if user_login %}
        <div id="boxFormBerita" class="card" style="display:none; margin-bottom:22px; border-left:4px solid #0A2540;">
            <h3 style="font-size:16px; color:#0A2540; margin-bottom:12px;">Terbitkan Berita Ketimpangan Fasilitas</h3>
            <form action="/berita" method="POST">
                <div style="display:grid; grid-template-columns:1.5fr 1fr 1fr; gap:12px;">
                    <div class="form-grp">
                        <label>Judul Berita</label>
                        <input type="text" name="judul" placeholder="Contoh: Kesenjangan Akses Air Bersih di Wilayah Pesisir" required>
                    </div>
                    <div class="form-grp">
                        <label>Kategori Berita</label>
                        <select name="kategori">
                            <option value="Kesehatan & Sanitasi">Kesehatan & Sanitasi</option>
                            <option value="Pendidikan & Digital">Pendidikan & Digital</option>
                            <option value="Infrastruktur & Akses">Infrastruktur & Akses</option>
                            <option value="Riset & Data">Riset & Data</option>
                        </select>
                    </div>
                    <div class="form-grp">
                        <label>Sektor Terkait</label>
                        <select name="topik">
                            {% for t in daftar_topik %}
                            <option value="{{ t.nama }}">{{ t.nama }}</option>
                            {% endfor %}
                        </select>
                    </div>
                </div>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
                    <div class="form-grp">
                        <label>Cakupan Wilayah</label>
                        <input type="text" name="wilayah" placeholder="Contoh: Kawasan Kepulauan & Perbatasan" required>
                    </div>
                    <div class="form-grp">
                        <label>Sumber / Referensi Data</label>
                        <input type="text" name="sumber" placeholder="Contoh: Kajian Layanan Publik 2026" required>
                    </div>
                </div>
                <div class="form-grp">
                    <label>Ringkasan Inti (1–2 Kalimat Langsung ke Pokok Masalah)</label>
                    <textarea name="ringkasan" rows="2" placeholder="Tuliskan inti ketimpangan fasilitas dan dampaknya bagi masyarakat..." required></textarea>
                </div>
                <div class="form-grp">
                    <label>3 Fakta Utama (Pisahkan dengan tanda titik koma ; )</label>
                    <input type="text" name="poin" placeholder="Fakta kondisi ...; Dampak warga ...; Kebutuhan pemerataan ..." required>
                </div>
                <div style="display:flex; gap:8px; justify-content:flex-end;">
                    <button type="button" class="btn-outline" onclick="toggleFormBerita()">Batal</button>
                    <button type="submit" class="btn-primary">Publikasikan Berita</button>
                </div>
            </form>
        </div>
        {% endif %}

        <!-- BERITA UTAMA (HEADLINE) -->
        {% if berita_utama %}
        <div class="headline-card">
            <div>
                <span class="pill-utama">Sorotan Utama • {{ berita_utama.kategori }}</span>
                <div style="font-size:12px; color:#64748B; font-weight:600; margin-bottom:6px;">
                    {{ berita_utama.tanggal }} • {{ berita_utama.wilayah }}
                </div>
                <h3 style="font-size:22px; font-weight:800; color:#0A2540; line-height:1.3; margin-bottom:10px;">
                    {{ berita_utama.judul }}
                </h3>
                <p style="font-size:14px; color:#334155; line-height:1.6; margin-bottom:16px;">
                    {{ berita_utama.ringkasan }}
                </p>
                <div style="display:flex; gap:10px; flex-wrap:wrap; align-items:center;">
                    <a href="/database?topik={{ berita_utama.topik | urlencode }}" class="btn-primary">Data Sektor {{ berita_utama.topik }}</a>
                    <a href="/laporkan" class="btn-outline">Laporkan Kondisi Serupa</a>
                </div>
            </div>

            <div class="headline-summary-box">
                <h4>Fakta Utama Ketimpangan</h4>
                <ul>
                    {% for poin in berita_utama.poin_inti %}
                    <li>{{ poin }}</li>
                    {% endfor %}
                </ul>
                <div style="font-size:11px; color:#64748B; border-top:1px solid #E2E8F0; padding-top:8px;">
                    Sumber: <strong style="color:#0A2540;">{{ berita_utama.sumber }}</strong>
                </div>
            </div>
        </div>
        {% endif %}

        <!-- TOOLBAR FILTER DINAMIS -->
        <div class="filter-toolbar">
            <div class="tab-group" id="tabKategori">
                <button type="button" class="tab-btn active" data-kat="semua" onclick="pilihKategori(this)">Semua</button>
                <button type="button" class="tab-btn" data-kat="kesehatan & sanitasi" onclick="pilihKategori(this)">Kesehatan & Sanitasi</button>
                <button type="button" class="tab-btn" data-kat="pendidikan & digital" onclick="pilihKategori(this)">Pendidikan & Digital</button>
                <button type="button" class="tab-btn" data-kat="infrastruktur & akses" onclick="pilihKategori(this)">Infrastruktur & Akses</button>
                <button type="button" class="tab-btn" data-kat="riset & data" onclick="pilihKategori(this)">Riset & Data</button>
            </div>
            <input type="text" id="inputCariBerita" class="search-news" onkeyup="saringBerita()" placeholder="Cari wilayah atau isu ketimpangan...">
        </div>

        <!-- DAFTAR KARTU BERITA -->
        <div class="news-grid" id="gridBerita">
            {% for b in daftar_berita %}
            <article class="news-card"
                data-kategori="{{ b.kategori|lower }}"
                data-search="{{ (b.judul ~ ' ' ~ b.wilayah ~ ' ' ~ b.topik ~ ' ' ~ b.sumber ~ ' ' ~ b.ringkasan)|lower }}">
                <div>
                    <div class="news-meta-top">
                        <span class="cat-tag">{{ b.kategori }}</span>
                        <span class="news-date">{{ b.tanggal }}</span>
                    </div>
                    <h3 class="news-title">{{ b.judul }}</h3>
                    <p class="news-excerpt">{{ b.ringkasan }}</p>
                </div>

                <div>
                    <div class="news-loc">
                        {{ b.wilayah }} • <span style="color:#0066CC;">{{ b.topik }}</span>
                    </div>
                    <div class="news-actions">
                        <button type="button" class="btn-detail" onclick="bukaModalBerita('{{ b.id }}')">Fakta Utama</button>
                        <a href="/database?topik={{ b.topik | urlencode }}" class="link-sektor">Data Sektor →</a>
                    </div>
                </div>
            </article>
            {% endfor %}
        </div>

        <div id="kosongBerita" style="display:none; text-align:center; padding:36px; background:#FFFFFF; border:1px solid #E2E8F0; border-radius:10px; color:#64748B; font-size:13px;">
            Tidak ditemukan berita yang sesuai dengan filter atau kata kunci tersebut.
        </div>
    </div>
</section>

<!-- MODAL RINGKASAN DETAIL -->
<div id="modalBerita" class="modal-overlay" onclick="tutupModalLuar(event)">
    <div class="modal-box">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
            <span id="mKategori" class="cat-tag">Kategori</span>
            <span id="mTanggal" class="news-date">Tanggal</span>
        </div>
        <h3 id="mJudul" style="font-size:19px; color:#0A2540; line-height:1.35; margin-bottom:6px;">Judul Berita</h3>
        <div id="mMeta" style="font-size:12px; color:#475569; font-weight:600;">Wilayah • Sumber</div>

        <div class="modal-points">
            <strong style="font-size:12px; color:#0066CC; display:block; margin-bottom:6px;">Poin-Poin Fakta Ketimpangan:</strong>
            <ul id="mPoinList"></ul>
        </div>

        <div style="display:flex; justify-content:flex-end; gap:10px;">
            <button type="button" class="btn-outline" onclick="tutupModalBerita()">Tutup</button>
            <a id="mLinkSektor" href="/database" class="btn-primary">Lihat Data Sektor</a>
        </div>
    </div>
</div>

<script>
const dataBeritaJS = {{ daftar_berita | tojson }};
let kategoriAktif = "semua";

function toggleFormBerita() {
    const box = document.getElementById("boxFormBerita");
    if (box) {
        box.style.display = box.style.display === "none" ? "block" : "none";
    }
}

function pilihKategori(btn) {
    document.querySelectorAll(".tab-btn").forEach(el => el.classList.remove("active"));
    btn.classList.add("active");
    kategoriAktif = btn.getAttribute("data-kat");
    saringBerita();
}

function saringBerita() {
    const kw = document.getElementById("inputCariBerita").value.toLowerCase().trim();
    const cards = document.querySelectorAll(".news-card");
    let tampil = 0;

    cards.forEach(card => {
        const kat = card.getAttribute("data-kategori");
        const teks = card.getAttribute("data-search");
        const cocokKat = (kategoriAktif === "semua" || kat === kategoriAktif);
        const cocokKw = (!kw || teks.includes(kw));

        if (cocokKat && cocokKw) {
            card.style.display = "flex";
            tampil++;
        } else {
            card.style.display = "none";
        }
    });

    document.getElementById("counterBerita").textContent = "Menampilkan " + tampil + " Berita";
    document.getElementById("kosongBerita").style.display = tampil === 0 ? "block" : "none";
}

function bukaModalBerita(id) {
    const item = dataBeritaJS.find(x => x.id === id);
    if (!item) return;

    document.getElementById("mKategori").textContent = item.kategori;
    document.getElementById("mTanggal").textContent = item.tanggal;
    document.getElementById("mJudul").textContent = item.judul;
    document.getElementById("mMeta").textContent = item.wilayah + " • " + item.sumber;

    const ul = document.getElementById("mPoinList");
    ul.innerHTML = "";
    item.poin_inti.forEach(p => {
        const li = document.createElement("li");
        li.textContent = p;
        ul.appendChild(li);
    });

    const link = document.getElementById("mLinkSektor");
    link.href = "/database?topik=" + encodeURIComponent(item.topik);
    link.textContent = "Lihat Data Sektor " + item.topik;

    document.getElementById("modalBerita").style.display = "flex";
}

function tutupModalBerita() {
    document.getElementById("modalBerita").style.display = "none";
}

function tutupModalLuar(e) {
    if (e.target.id === "modalBerita") {
        tutupModalBerita();
    }
}

document.addEventListener("keydown", function(e) {
    if (e.key === "Escape") {
        tutupModalBerita();
    }
});
</script>
"""

@berita_bp.route("/berita", methods=["GET", "POST"])
def berita():
    rilis_sukses = False

    if request.method == "POST" and session.get("user_login"):
        poin_raw = request.form.get("poin", "")
        poin_list = [p.strip() for p in poin_raw.split(";") if p.strip()]
        if not poin_list:
            poin_list = [request.form.get("ringkasan", "").strip()]

        for b in DAFTAR_BERITA:
            b["unggulan"] = False

        DAFTAR_BERITA.insert(0, {
            "id": f"BR-{len(DAFTAR_BERITA) + 1:02d}",
            "unggulan": True,
            "kategori": request.form.get("kategori", "Kesehatan & Sanitasi"),
            "tanggal": datetime.now().strftime("%d %b %Y"),
            "wilayah": request.form.get("wilayah", "").strip(),
            "topik": request.form.get("topik", "Kesehatan").strip(),
            "sumber": request.form.get("sumber", "").strip(),
            "judul": request.form.get("judul", "").strip(),
            "ringkasan": request.form.get("ringkasan", "").strip(),
            "poin_inti": poin_list,
        })
        rilis_sukses = True

    berita_utama = next((b for b in DAFTAR_BERITA if b.get("unggulan")), DAFTAR_BERITA[0] if DAFTAR_BERITA else None)

    return render_page(
        BERITA_HTML,
        "berita",
        daftar_berita=DAFTAR_BERITA,
        berita_utama=berita_utama,
        daftar_topik=DAFTAR_TOPIK,
        rilis_sukses=rilis_sukses,
    )