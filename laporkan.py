import os
from flask import Blueprint, request, redirect, url_for, session
from werkzeug.utils import secure_filename
from database import db, DAFTAR_TOPIK
from layout import render_page

laporkan_bp = Blueprint("laporkan", __name__)

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "uploads")
IMAGE_EXTS = {"jpg", "jpeg", "png", "gif", "webp"}
VIDEO_EXTS = {"mp4", "webm", "ogg", "mov"}

LAPORKAN_HTML = """
<style>
    .lapor-grid {
        max-width: 1180px;
        margin: auto;
        display: grid;
        grid-template-columns: 1.15fr 1fr;
        gap: 26px;
        align-items: start;
    }
    @media (max-width: 960px) {
        .lapor-grid { grid-template-columns: 1fr; }
    }
    .row-2 {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
    }
    @media (max-width: 600px) {
        .row-2 { grid-template-columns: 1fr; }
    }
    .section-divider {
        font-size: 12px;
        font-weight: 800;
        color: #0066CC;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin: 16px 0 10px;
        padding-bottom: 5px;
        border-bottom: 1px solid #DBEAFE;
    }

    .upload-area {
        border: 2px dashed #93C5FD;
        background: #F8FAFC;
        border-radius: 8px;
        padding: 14px;
        text-align: center;
        transition: 0.2s;
    }
    .upload-area:hover {
        background: #EFF6FF;
        border-color: #0066CC;
    }
    .preview-container {
        margin-top: 10px;
        display: none;
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        padding: 8px;
    }
    .preview-container img,
    .preview-container video {
        width: 100%;
        max-height: 210px;
        border-radius: 6px;
        object-fit: cover;
        display: block;
    }

    .tracker-scroll {
        max-height: 760px;
        overflow-y: auto;
        padding-right: 4px;
        scrollbar-width: thin;
        scrollbar-color: #0284C7 #F1F5F9;
    }
    .tracker-card {
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-left: 4px solid #0066CC;
        border-radius: 8px;
        padding: 14px 16px;
        margin-bottom: 14px;
    }
    .meta-row {
        font-size: 12px;
        color: #334155;
        margin-bottom: 4px;
        line-height: 1.5;
    }
    .meta-label {
        font-weight: 700;
        color: #0A2540;
    }
    .media-bukti {
        margin: 10px 0;
        border-radius: 8px;
        overflow: hidden;
        border: 1px solid #CBD5E1;
        background: #0F172A;
    }
    .media-bukti img {
        width: 100%;
        max-height: 220px;
        object-fit: cover;
        display: block;
    }
    .media-bukti video {
        width: 100%;
        max-height: 220px;
        display: block;
    }
    .stepper {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 6px;
        margin: 12px 0;
    }
    .step-item {
        text-align: center;
        font-size: 10px;
        color: #94A3B8;
        font-weight: 600;
    }
    .step-bar {
        height: 6px;
        border-radius: 4px;
        background: #E2E8F0;
        margin-bottom: 5px;
        transition: 0.3s;
    }
    .step-item.done { color: #0A2540; font-weight: 700; }
    .step-item.done .step-bar { background: #0066CC; }

    .log-box {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 8px 10px;
        font-size: 11px;
        color: #475569;
        margin-top: 8px;
    }
    .log-box li {
        margin-left: 14px;
        margin-bottom: 3px;
    }
    .btn-hapus {
        background: #FEF2F2;
        color: #DC2626;
        border: 1px solid #FECACA;
        font-size: 11px;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 6px;
        cursor: pointer;
        transition: 0.2s;
    }
    .btn-hapus:hover {
        background: #DC2626;
        color: #FFFFFF;
        border-color: #DC2626;
    }
    .admin-bar {
        margin-top: 10px;
        padding-top: 8px;
        border-top: 1px dashed #CBD5E1;
        display: flex;
        justify-content: flex-end;
        align-items: center;
    }
</style>

<section class="container bg-soft">
    <div class="lapor-grid">
        <!-- KOLOM KIRI: FORMULIR PELAPORAN -->
        <div class="card">
            <h2 style="font-size:21px; color:#0A2540; margin-bottom:4px;">Formulir Pelaporan Ketimpangan</h2>
            <p style="font-size:13px; color:#64748B; margin-bottom:14px;">Lengkapi detail lokasi, instansi tujuan, serta dokumentasi kondisi lapangan.</p>

            {% if sukses_tiket %}
            <div style="background:#EFF6FF; border:1px solid #38BDF8; color:#0A2540; padding:12px 16px; border-radius:8px; margin-bottom:16px; font-size:13px;">
                Laporan berhasil dikirim dengan nomor tiket <strong>{{ sukses_tiket }}</strong>. Status penanganan dapat dipantau pada panel di sebelah kanan.
            </div>
            {% endif %}

            {% if hapus_tiket %}
            <div style="background:#FEF2F2; border:1px solid #FECACA; color:#991B1B; padding:12px 16px; border-radius:8px; margin-bottom:16px; font-size:13px;">
                Laporan dengan nomor tiket <strong>{{ hapus_tiket }}</strong> telah dihapus dari sistem.
            </div>
            {% endif %}

            <form action="/laporkan" method="POST" enctype="multipart/form-data">
                <div class="section-divider">1. Identitas Pelapor & Tujuan Instansi</div>
                <div class="row-2">
                    <div class="form-grp">
                        <label>Nama Pelapor / Komunitas</label>
                        <input type="text" name="pelapor" value="{{ user_login or '' }}" placeholder="Contoh: Warga Desa / Karang Taruna" required>
                    </div>
                    <div class="form-grp">
                        <label>Topik Fasilitas Publik</label>
                        <select name="topik" id="selectTopik" onchange="sarankanInstansi()">
                            {% for t in daftar_topik %}
                            <option value="{{ t.nama }}">{{ t.nama }}</option>
                            {% endfor %}
                        </select>
                    </div>
                </div>

                <div class="form-grp">
                    <label>Tertuju Kepada (Kementerian / Instansi Berwenang)</label>
                    <select name="instansi" id="selectInstansi" required>
                        <option value="Kementerian Kesehatan RI (Kemenkes)">Kementerian Kesehatan RI (Kemenkes)</option>
                        <option value="Kementerian Pendidikan Dasar dan Menengah RI (Kemendikdasmen)">Kementerian Pendidikan Dasar dan Menengah RI (Kemendikdasmen)</option>
                        <option value="Kementerian Pendidikan Tinggi, Sains, dan Teknologi RI (Kemdiktisaintek)">Kementerian Pendidikan Tinggi, Sains, dan Teknologi RI (Kemdiktisaintek)</option>
                        <option value="Kementerian Sosial RI (Kemensos)">Kementerian Sosial RI (Kemensos)</option>
                        <option value="Kementerian Pekerjaan Umum RI (Kementerian PU)">Kementerian Pekerjaan Umum RI (Kementerian PU)</option>
                        <option value="Kementerian Perhubungan RI (Kemenhub)">Kementerian Perhubungan RI (Kemenhub)</option>
                        <option value="Kementerian Energi dan Sumber Daya Mineral RI (Kementerian ESDM)">Kementerian Energi dan Sumber Daya Mineral RI (Kementerian ESDM)</option>
                        <option value="Kementerian Komunikasi dan Digital RI (Komdigi)">Kementerian Komunikasi dan Digital RI (Komdigi)</option>
                        <option value="Kementerian Lingkungan Hidup RI (KLH) / BNPB">Kementerian Lingkungan Hidup RI (KLH) / BNPB</option>
                        <option value="Kementerian Desa dan PDT RI (Kemendes PDT)">Kementerian Desa dan PDT RI (Kemendes PDT)</option>
                        <option value="Pemerintah Daerah / Dinas Terkait Setempat">Pemerintah Daerah / Dinas Terkait Setempat</option>
                    </select>
                </div>

                <div class="section-divider">2. Lokasi & Alamat Lengkap Wilayah</div>
                <div class="row-2">
                    <div class="form-grp">
                        <label>Pulau</label>
                        <select name="pulau" id="selectPulau" onchange="updateProvinsi()" required>
                            <option value="">-- Pilih Pulau --</option>
                        </select>
                    </div>
                    <div class="form-grp">
                        <label>Provinsi</label>
                        <select name="provinsi" id="selectProvinsi" onchange="updateKota()" required>
                            <option value="">-- Pilih Provinsi --</option>
                        </select>
                    </div>
                </div>

                <div class="row-2">
                    <div class="form-grp">
                        <label>Kota / Kabupaten</label>
                        <select name="kota" id="selectKota" required>
                            <option value="">-- Pilih Kota/Kabupaten --</option>
                        </select>
                    </div>
                    <div class="form-grp">
                        <label>Kecamatan</label>
                        <input type="text" name="kecamatan" placeholder="Contoh: Tembalang" required>
                    </div>
                </div>

                <div class="row-2">
                    <div class="form-grp">
                        <label>Kelurahan / Desa</label>
                        <input type="text" name="kelurahan" placeholder="Contoh: Bulusan" required>
                    </div>
                    <div class="form-grp">
                        <label>Tingkat Urgensi (Skala 1 - 10)</label>
                        <input type="number" name="urgensi" min="1" max="10" value="8" required>
                    </div>
                </div>

                <div class="form-grp">
                    <label>Alamat Lengkap (Nama Jalan, RT / RW, Patokan Lokasi)</label>
                    <input type="text" name="alamat" placeholder="Contoh: Jl. Prof. Soedarto No. 15, RT 03 / RW 02, Dekat Balai Desa" required>
                </div>

                <div class="section-divider">3. Detail Kondisi & Dokumentasi Lapangan</div>
                <div class="form-grp">
                    <label>Deskripsi Ketimpangan Fasilitas</label>
                    <textarea name="deskripsi" rows="3" placeholder="Jelaskan kondisi fasilitas yang rusak, kurang, atau belum tersedia di lokasi..." required></textarea>
                </div>

                <div class="form-grp">
                    <label>Unggah Dokumentasi (Foto atau Video Bukti Lapangan)</label>
                    <div class="upload-area">
                        <input type="file" name="dokumentasi" id="inputDokumentasi" accept="image/*,video/*" onchange="previewMedia(this)" style="background:transparent; border:none; padding:4px;">
                        <div style="font-size:11px; color:#64748B; margin-top:4px;">
                            Format didukung: JPG, PNG, WEBP (Foto) atau MP4, WEBM, MOV (Video).
                        </div>
                        <div id="mediaPreviewBox" class="preview-container"></div>
                    </div>
                </div>

                <button type="submit" class="btn-primary" style="width:100%; padding:12px;">Kirim Laporan</button>
            </form>
        </div>

        <!-- KOLOM KANAN: PANTAU PERKEMBANGAN LAPORAN -->
        <div class="card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
                <h3 style="font-size:18px; color:#0A2540;">Pantau Perkembangan Laporan</h3>
                {% if user_login %}
                    <span class="badge b-tinggi">Akun: {{ user_login }}</span>
                {% else %}
                    <span class="badge b-rendah">Pengunjung</span>
                {% endif %}
            </div>
            <p style="font-size:12px; color:#64748B; margin-bottom:14px;">Lacak status disposisi kementerian dan progres penanganan berdasarkan nomor tiket atau wilayah.</p>

            <form action="/laporkan" method="GET" style="display:flex; gap:8px; margin-bottom:16px;">
                <input type="text" name="tiket" value="{{ cari_tiket }}" placeholder="Cari ID Tiket (mis. GAP-011) atau wilayah..." style="flex:1; padding:9px 12px; border:1px solid #CBD5E1; border-radius:6px; font-size:13px;">
                <button type="submit" class="btn-primary" style="padding:9px 14px;">Lacak</button>
                {% if cari_tiket %}
                <a href="/laporkan" class="btn-outline" style="padding:9px 12px;">Reset</a>
                {% endif %}
            </form>

            <div class="tracker-scroll">
                {% if daftar_pantau %}
                    {% for item in daftar_pantau %}
                    <div class="tracker-card">
                        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px; flex-wrap:wrap;">
                            <span style="font-weight:800; font-size:14px; color:#0A2540;">{{ item.tiket }} • {{ item.topik }}</span>
                            <div style="display:flex; align-items:center; gap:6px;">
                                <span class="badge {% if item.tahap == 4 %}b-tinggi{% elif item.tahap >= 2 %}b-sedang{% else %}b-rendah{% endif %}">
                                    Tahap {{ item.tahap }}/4: {{ item.get_status_progres() }}
                                </span>
                                <form action="/hapus-laporan" method="POST" style="margin:0;" onsubmit="return confirm('Hapus laporan {{ item.tiket }} karena kesalahan input?');">
                                    <input type="hidden" name="tiket" value="{{ item.tiket }}">
                                    <input type="hidden" name="next" value="/laporkan">
                                    <button type="submit" class="btn-hapus" title="Hapus laporan">Hapus</button>
                                </form>
                            </div>
                        </div>

                        <div class="meta-row">
                            <span class="meta-label">Tertuju:</span> <span style="color:#0066CC; font-weight:600;">{{ item.instansi }}</span>
                        </div>
                        <div class="meta-row">
                            <span class="meta-label">Lokasi:</span> {{ item.get_alamat_lengkap() }}
                        </div>
                        <p style="font-size:12px; color:#475569; margin:6px 0 8px;">"{{ item.deskripsi }}"</p>

                        {% if item.dokumentasi_url %}
                        <div class="media-bukti">
                            {% if item.dokumentasi_tipe == 'video' %}
                                <video controls>
                                    <source src="{{ item.dokumentasi_url }}">
                                    Browser Anda tidak mendukung pemutar video.
                                </video>
                            {% else %}
                                <img src="{{ item.dokumentasi_url }}" alt="Dokumentasi {{ item.tiket }}">
                            {% endif %}
                        </div>
                        {% endif %}

                        <div class="stepper">
                            <div class="step-item {% if item.tahap >= 1 %}done{% endif %}">
                                <div class="step-bar"></div>
                                1. Diterima
                            </div>
                            <div class="step-item {% if item.tahap >= 2 %}done{% endif %}">
                                <div class="step-bar"></div>
                                2. Disposisi
                            </div>
                            <div class="step-item {% if item.tahap >= 3 %}done{% endif %}">
                                <div class="step-bar"></div>
                                3. Verifikasi
                            </div>
                            <div class="step-item {% if item.tahap == 4 %}done{% endif %}">
                                <div class="step-bar"></div>
                                4. Selesai
                            </div>
                        </div>

                        <div class="log-box">
                            <strong style="color:#0A2540;">Riwayat Progres:</strong>
                            <ul>
                                {% for log in item.riwayat_progres %}
                                <li>{{ log }}</li>
                                {% endfor %}
                            </ul>
                        </div>

                        <div class="admin-bar">
                            {% if user_login %}
                                {% if item.tahap < 4 %}
                                <form action="/update-progres" method="POST">
                                    <input type="hidden" name="tiket" value="{{ item.tiket }}">
                                    <button type="submit" class="btn-primary" style="font-size:11px; padding:6px 12px;">
                                        Lanjut Tahap {{ item.tahap + 1 }}
                                    </button>
                                </form>
                                {% else %}
                                <span style="font-size:11px; font-weight:700; color:#0066CC;">Penanganan Selesai</span>
                                {% endif %}
                            {% else %}
                                <span style="font-size:11px; color:#64748B;">
                                    Silakan <a href="/login" style="color:#0066CC; font-weight:700; text-decoration:none;">Sign In</a> untuk memperbarui tahap
                                </span>
                            {% endif %}
                        </div>
                    </div>
                    {% endfor %}
                {% else %}
                    <div style="text-align:center; padding:30px; color:#94A3B8; font-size:13px;">
                        Tidak ditemukan laporan dengan kata kunci "{{ cari_tiket }}".
                    </div>
                {% endif %}
            </div>
        </div>
    </div>
</section>

<script>
function previewMedia(input) {
    const box = document.getElementById("mediaPreviewBox");
    box.innerHTML = "";
    if (input.files && input.files[0]) {
        const file = input.files[0];
        const url = URL.createObjectURL(file);
        box.style.display = "block";

        if (file.type.startsWith("video/")) {
            const vid = document.createElement("video");
            vid.src = url;
            vid.controls = true;
            box.appendChild(vid);
        } else if (file.type.startsWith("image/")) {
            const img = document.createElement("img");
            img.src = url;
            box.appendChild(img);
        }
    } else {
        box.style.display = "none";
    }
}

const dataWilayah = {
    "Sumatera": {
        "Aceh": ["Kota Banda Aceh", "Kota Sabang", "Kab. Aceh Besar", "Kab. Aceh Tengah", "Kab. Simeulue"],
        "Sumatera Utara": ["Kota Medan", "Kota Binjai", "Kab. Deli Serdang", "Kab. Nias", "Kab. Tapanuli Tengah"],
        "Sumatera Barat": ["Kota Padang", "Kota Bukittinggi", "Kab. Kepulauan Mentawai", "Kab. Agam", "Kab. Solok"],
        "Riau": ["Kota Pekanbaru", "Kota Dumai", "Kab. Kampar", "Kab. Kepulauan Meranti", "Kab. Bengkalis"],
        "Kepulauan Riau": ["Kota Batam", "Kota Tanjungpinang", "Kab. Bintan", "Kab. Natuna", "Kab. Kepulauan Anambas"],
        "Jambi": ["Kota Jambi", "Kota Sungai Penuh", "Kab. Kerinci", "Kab. Muaro Jambi"],
        "Sumatera Selatan": ["Kota Palembang", "Kota Lubuklinggau", "Kab. Banyuasin", "Kab. Musi Rawas"],
        "Kepulauan Bangka Belitung": ["Kota Pangkalpinang", "Kab. Bangka", "Kab. Belitung"],
        "Bengkulu": ["Kota Bengkulu", "Kab. Rejang Lebong", "Kab. Bengkulu Utara", "Kab. Enggano"],
        "Lampung": ["Kota Bandar Lampung", "Kota Metro", "Kab. Lampung Selatan", "Kab. Pesisir Barat"]
    },
    "Jawa": {
        "DKI Jakarta": ["Kota Jakarta Pusat", "Kota Jakarta Utara", "Kota Jakarta Barat", "Kota Jakarta Selatan", "Kota Jakarta Timur", "Kab. Kepulauan Seribu"],
        "Jawa Barat": ["Kota Bandung", "Kota Bekasi", "Kota Depok", "Kota Bogor", "Kab. Bandung", "Kab. Garut", "Kab. Sukabumi", "Kab. Cianjur"],
        "Banten": ["Kota Serang", "Kota Tangerang", "Kota Tangerang Selatan", "Kab. Pandeglang", "Kab. Lebak"],
        "Jawa Tengah": ["Kota Semarang", "Kota Surakarta", "Kota Magelang", "Kab. Semarang", "Kab. Demak", "Kab. Brebes", "Kab. Banyumas", "Kab. Cilacap"],
        "DI Yogyakarta": ["Kota Yogyakarta", "Kab. Sleman", "Kab. Bantul", "Kab. Gunungkidul", "Kab. Kulon Progo"],
        "Jawa Timur": ["Kota Surabaya", "Kota Malang", "Kota Kediri", "Kab. Banyuwangi", "Kab. Jember", "Kab. Sumenep", "Kab. Pacitan"]
    },
    "Kalimantan": {
        "Kalimantan Barat": ["Kota Pontianak", "Kota Singkawang", "Kab. Sambas", "Kab. Kapuas Hulu", "Kab. Ketapang"],
        "Kalimantan Tengah": ["Kota Palangka Raya", "Kab. Kotawaringin Timur", "Kab. Kapuas", "Kab. Murung Raya"],
        "Kalimantan Selatan": ["Kota Banjarmasin", "Kota Banjarbaru", "Kab. Banjar", "Kab. Kotabaru"],
        "Kalimantan Timur": ["Kota Samarinda", "Kota Balikpapan", "Kota Bontang", "Kab. Kutai Kartanegara", "Kab. Mahakam Ulu"],
        "Kalimantan Utara": ["Kota Tarakan", "Kab. Bulungan", "Kab. Nunukan", "Kab. Malinau"]
    },
    "Sulawesi": {
        "Sulawesi Utara": ["Kota Manado", "Kota Bitung", "Kab. Kepulauan Talaud", "Kab. Kepulauan Sangihe", "Kab. Minahasa"],
        "Gorontalo": ["Kota Gorontalo", "Kab. Gorontalo", "Kab. Pohuwato", "Kab. Boalemo"],
        "Sulawesi Tengah": ["Kota Palu", "Kab. Donggala", "Kab. Poso", "Kab. Banggai Kepulauan"],
        "Sulawesi Barat": ["Kota Mamuju", "Kab. Majene", "Kab. Polewali Mandar", "Kab. Mamasa"],
        "Sulawesi Selatan": ["Kota Makassar", "Kota Parepare", "Kab. Gowa", "Kab. Bone", "Kab. Kepulauan Selayar"],
        "Sulawesi Tenggara": ["Kota Kendari", "Kota Baubau", "Kab. Wakatobi", "Kab. Konawe", "Kab. Muna"]
    },
    "Bali & Nusa Tenggara": {
        "Bali": ["Kota Denpasar", "Kab. Badung", "Kab. Gianyar", "Kab. Buleleng", "Kab. Karangasem"],
        "Nusa Tenggara Barat": ["Kota Mataram", "Kota Bima", "Kab. Lombok Timur", "Kab. Sumbawa", "Kab. Dompu"],
        "Nusa Tenggara Timur": ["Kota Kupang", "Kab. Kupang", "Kab. Sumba Timur", "Kab. Manggarai Barat", "Kab. Alor", "Kab. Rote Ndao"]
    },
    "Maluku & Papua": {
        "Maluku": ["Kota Ambon", "Kota Tual", "Kab. Maluku Tengah", "Kab. Kepulauan Tanimbar", "Kab. Buru"],
        "Maluku Utara": ["Kota Ternate", "Kota Tidore Kepulauan", "Kab. Halmahera Utara", "Kab. Pulau Morotai"],
        "Papua": ["Kota Jayapura", "Kab. Jayapura", "Kab. Biak Numfor", "Kab. Kepulauan Yapen"],
        "Papua Barat": ["Kab. Manokwari", "Kab. Fakfak", "Kab. Teluk Bintuni", "Kab. Kaimana"],
        "Papua Selatan": ["Kab. Merauke", "Kab. Asmat", "Kab. Mappi", "Kab. Boven Digoel"],
        "Papua Tengah": ["Kab. Mimika", "Kab. Nabire", "Kab. Paniai", "Kab. Puncak Jaya"],
        "Papua Pegunungan": ["Kab. Jayawijaya", "Kab. Yahukimo", "Kab. Pegunungan Bintang"],
        "Papua Barat Daya": ["Kota Sorong", "Kab. Sorong", "Kab. Raja Ampat", "Kab. Tambrauw"]
    }
};

const elPulau = document.getElementById("selectPulau");
const elProvinsi = document.getElementById("selectProvinsi");
const elKota = document.getElementById("selectKota");

Object.keys(dataWilayah).forEach(pulau => {
    const opt = document.createElement("option");
    opt.value = pulau;
    opt.textContent = pulau;
    elPulau.appendChild(opt);
});

function updateProvinsi() {
    const pulau = elPulau.value;
    elProvinsi.innerHTML = '<option value="">-- Pilih Provinsi --</option>';
    elKota.innerHTML = '<option value="">-- Pilih Kota/Kabupaten --</option>';
    if (pulau && dataWilayah[pulau]) {
        Object.keys(dataWilayah[pulau]).forEach(prov => {
            const opt = document.createElement("option");
            opt.value = prov;
            opt.textContent = prov;
            elProvinsi.appendChild(opt);
        });
    }
}

function updateKota() {
    const pulau = elPulau.value;
    const prov = elProvinsi.value;
    elKota.innerHTML = '<option value="">-- Pilih Kota/Kabupaten --</option>';
    if (pulau && prov && dataWilayah[pulau][prov]) {
        dataWilayah[pulau][prov].forEach(kota => {
            const opt = document.createElement("option");
            opt.value = kota;
            opt.textContent = kota;
            elKota.appendChild(opt);
        });
    }
}

function sarankanInstansi() {
    const topik = document.getElementById("selectTopik").value;
    const instansi = document.getElementById("selectInstansi");
    const pemetaan = {
        "Kesehatan": "Kementerian Kesehatan RI (Kemenkes)",
        "Pendidikan": "Kementerian Pendidikan Dasar dan Menengah RI (Kemendikdasmen)",
        "Infrastruktur": "Kementerian Pekerjaan Umum RI (Kementerian PU)",
        "Air & Sanitasi": "Kementerian Pekerjaan Umum RI (Kementerian PU)",
        "Transportasi & Akses": "Kementerian Perhubungan RI (Kemenhub)",
        "Energi & Listrik": "Kementerian Energi dan Sumber Daya Mineral RI (Kementerian ESDM)",
        "Telekomunikasi & Digital": "Kementerian Komunikasi dan Digital RI (Komdigi)",
        "Sosial & Kesejahteraan": "Kementerian Sosial RI (Kemensos)",
        "Lingkungan & Kebencanaan": "Kementerian Lingkungan Hidup RI (KLH) / BNPB",
        "Ekonomi & Pasar Rakyat": "Kementerian Desa dan PDT RI (Kemendes PDT)"
    };
    if (pemetaan[topik]) {
        instansi.value = pemetaan[topik];
    }
}
</script>
"""

@laporkan_bp.route("/laporkan", methods=["GET", "POST"])
def laporkan():
    sukses_tiket = None
    hapus_tiket = request.args.get("deleted")

    if request.method == "POST":
        tiket_baru = db.buat_tiket_baru()
        dok_url = None
        dok_tipe = None

        file = request.files.get("dokumentasi")
        if file and file.filename:
            safe_name = secure_filename(file.filename)
            ext = safe_name.rsplit(".", 1)[-1].lower() if "." in safe_name else ""
            if ext in IMAGE_EXTS or ext in VIDEO_EXTS:
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                final_filename = f"{tiket_baru}_{safe_name}"
                file.save(os.path.join(UPLOAD_FOLDER, final_filename))
                dok_url = f"/static/uploads/{final_filename}"
                dok_tipe = "video" if ext in VIDEO_EXTS else "foto"

        sukses_tiket = db.tambah_laporan(
            pelapor=request.form.get("pelapor"),
            pulau=request.form.get("pulau"),
            provinsi=request.form.get("provinsi"),
            kota=request.form.get("kota"),
            kecamatan=request.form.get("kecamatan"),
            kelurahan=request.form.get("kelurahan"),
            alamat=request.form.get("alamat"),
            instansi=request.form.get("instansi"),
            topik=request.form.get("topik"),
            deskripsi=request.form.get("deskripsi"),
            urgensi=request.form.get("urgensi"),
            tiket=tiket_baru,
            dokumentasi_url=dok_url,
            dokumentasi_tipe=dok_tipe,
        )

    cari_tiket = request.args.get("tiket", "").strip()
    if cari_tiket:
        kw = cari_tiket.lower()
        daftar_pantau = [
            x for x in db.semua_laporan
            if kw in x.tiket.lower() or kw in x.wilayah.lower() or kw in x.instansi.lower() or kw in x.topik.lower()
        ]
    else:
        daftar_pantau = db.semua_laporan

    return render_page(
        LAPORKAN_HTML,
        "laporkan",
        daftar_topik=DAFTAR_TOPIK,
        sukses_tiket=sukses_tiket,
        hapus_tiket=hapus_tiket,
        daftar_pantau=daftar_pantau,
        cari_tiket=cari_tiket,
    )

@laporkan_bp.route("/hapus-laporan", methods=["POST"])
def hapus_laporan():
    tiket = request.form.get("tiket")
    next_url = request.form.get("next") or url_for("laporkan.laporkan")
    db.hapus_laporan(tiket)
    if next_url == "/laporkan":
        return redirect(url_for("laporkan.laporkan", deleted=tiket))
    return redirect(url_for("daftar_data.database", deleted=tiket))

@laporkan_bp.route("/verifikasi", methods=["POST"])
def verifikasi():
    if not session.get("user_login"):
        return redirect(url_for("login.login"))
    db.verifikasi_berikutnya()
    next_url = request.form.get("next") or url_for("daftar_data.database")
    return redirect(next_url)

@laporkan_bp.route("/update-progres", methods=["POST"])
def update_progres():
    if not session.get("user_login"):
        return redirect(url_for("login.login"))
    tiket = request.form.get("tiket")
    db.majukan_progres(tiket)
    return redirect(url_for("laporkan.laporkan"))