from flask import Blueprint
from layout import render_page

regulasi_bp = Blueprint("regulasi", __name__)

REGULASI_HTML = """
<style>
    .reg-wrap {
        max-width: 1080px;
        margin: auto;
    }
    .reg-header {
        text-align: center;
        margin-bottom: 30px;
    }
    .reg-header p {
        color: #475569;
        font-size: 14px;
        max-width: 720px;
        margin: 8px auto 0;
        line-height: 1.6;
    }
    .reg-section-title {
        font-size: 17px;
        font-weight: 800;
        color: #0A2540;
        margin-bottom: 14px;
        padding-bottom: 8px;
        border-bottom: 2px solid #DBEAFE;
    }
    .reg-section-title span {
        color: #0066CC;
    }

    /* Langkah Tata Cara */
    .step-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
        gap: 16px;
        margin-bottom: 28px;
    }
    .step-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #0066CC;
        border-radius: 10px;
        padding: 18px 16px;
    }
    .step-num {
        display: inline-block;
        background: #EFF6FF;
        color: #0066CC;
        border: 1px solid #BFDBFE;
        font-size: 11px;
        font-weight: 800;
        padding: 3px 9px;
        border-radius: 4px;
        margin-bottom: 10px;
        letter-spacing: 0.4px;
    }
    .step-card h4 {
        font-size: 14px;
        color: #0A2540;
        margin-bottom: 6px;
    }
    .step-card p {
        font-size: 12px;
        color: #475569;
        line-height: 1.55;
    }

    /* Ketentuan 2 Kolom */
    .rules-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 22px;
        margin-bottom: 28px;
    }
    @media (max-width: 820px) {
        .rules-grid { grid-template-columns: 1fr; }
    }
    .rule-list {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    .rule-list li {
        position: relative;
        padding-left: 16px;
        font-size: 13px;
        color: #334155;
        line-height: 1.6;
        margin-bottom: 10px;
    }
    .rule-list li::before {
        content: "";
        position: absolute;
        left: 0;
        top: 8px;
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #0066CC;
    }

    /* Skala Urgensi */
    .urgensi-item {
        padding: 10px 12px;
        border-radius: 8px;
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        margin-bottom: 10px;
    }
    .urgensi-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 4px;
    }

    /* Alur 4 Tahap */
    .flow-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 14px;
        margin-bottom: 28px;
    }
    .flow-card {
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-left: 4px solid #0A2540;
        border-radius: 8px;
        padding: 14px 16px;
    }
    .flow-card h4 {
        font-size: 13px;
        color: #0A2540;
        margin-bottom: 4px;
    }
    .flow-card p {
        font-size: 12px;
        color: #475569;
        line-height: 1.5;
    }

    .cta-box {
        background: #EFF6FF;
        border: 1px solid #93C5FD;
        border-radius: 10px;
        padding: 20px 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 16px;
    }
</style>

<section class="container bg-soft">
    <div class="reg-wrap">
        <div class="reg-header">
            <h2 class="sec-title">Regulasi & Ketentuan <span>Laporan</span></h2>
            <p>Pedoman resmi tata cara pengiriman laporan, persyaratan kelengkapan data wilayah, standar bukti lapangan, serta mekanisme verifikasi pada Portal GAP-OUT.</p>
        </div>

        <!-- 1. TATA CARA PENGIRIMAN LAPORAN -->
        <h3 class="reg-section-title">1. Tata Cara <span>Pengiriman Laporan</span></h3>
        <div class="step-grid">
            <div class="step-card">
                <span class="step-num">LANGKAH 01</span>
                <h4>Pilih Sektor & Instansi</h4>
                <p>Tentukan satu dari 10 topik fasilitas publik yang sesuai serta pilih kementerian atau instansi berwenang yang dituju.</p>
            </div>
            <div class="step-card">
                <span class="step-num">LANGKAH 02</span>
                <h4>Lengkapi Lokasi Detail</h4>
                <p>Isi hierarki wilayah mulai dari Pulau, Provinsi, Kota/Kabupaten, Kecamatan, Kelurahan/Desa, hingga alamat jalan dan patokan.</p>
            </div>
            <div class="step-card">
                <span class="step-num">LANGKAH 03</span>
                <h4>Tentukan Tingkat Urgensi</h4>
                <p>Berikan penilaian indeks urgensi pada skala 1 sampai 10 berdasarkan tingkat kerusakan dan dampak terhadap warga sekitar.</p>
            </div>
            <div class="step-card">
                <span class="step-num">LANGKAH 04</span>
                <h4>Unggah Dokumentasi</h4>
                <p>Lampirkan foto (JPG, PNG, WEBP) atau rekaman video (MP4, WEBM, MOV) kondisi lapangan sebagai bukti pendukung verifikasi.</p>
            </div>
            <div class="step-card">
                <span class="step-num">LANGKAH 05</span>
                <h4>Simpan Nomor Tiket</h4>
                <p>Setelah dikirim, sistem menerbitkan tiket pelacakan (format GAP-XXX) untuk memantau progres disposisi hingga selesai.</p>
            </div>
        </div>

        <!-- 2. KETENTUAN PENGIRIMAN & STANDAR URGENSI -->
        <div class="rules-grid">
            <div class="card">
                <h3 class="reg-section-title">2. Ketentuan <span>Kelayakan Laporan</span></h3>
                <ul class="rule-list">
                    <li><strong>Objek Fasilitas Publik:</strong> Laporan wajib berkaitan dengan sarana dan prasarana layanan umum, bukan sengketa lahan pribadi atau kepentingan komersial.</li>
                    <li><strong>Keakuratan Data Wilayah:</strong> Pelapor wajib mencantumkan nama kecamatan, kelurahan/desa, serta patokan lokasi yang dapat diverifikasi oleh tim survei.</li>
                    <li><strong>Bahasa Objektif & Faktual:</strong> Uraian kondisi lapangan ditulis secara jelas, ringkas, dan bebas dari unsur SARA, fitnah, maupun ujaran kebencian.</li>
                    <li><strong>Keaslian Bukti Visual:</strong> Foto atau video yang diunggah harus menggambarkan kondisi aktual di lokasi yang dilaporkan tanpa rekayasa digital.</li>
                    <li><strong>Pembatalan Kesalahan Input:</strong> Apabila terjadi kekeliruan penulisan data setelah pengiriman, pelapor dapat menghapus tiket terkait pada panel pemantauan.</li>
                </ul>
            </div>

            <div class="card">
                <h3 class="reg-section-title">3. Pedoman <span>Skala Urgensi</span></h3>
                <div class="urgensi-item">
                    <div class="urgensi-head">
                        <strong style="font-size:13px; color:#0A2540;">Skala 8 – 10 (Prioritas Tinggi)</strong>
                        <span class="badge b-tinggi">Kritis</span>
                    </div>
                    <p style="font-size:12px; color:#475569; line-height:1.5;">Fasilitas rusak berat, tidak dapat beroperasi sama sekali, terisolasi, atau membahayakan keselamatan masyarakat sehingga memerlukan intervensi segera.</p>
                </div>
                <div class="urgensi-item">
                    <div class="urgensi-head">
                        <strong style="font-size:13px; color:#0A2540;">Skala 5 – 7 (Perlu Penanganan)</strong>
                        <span class="badge b-sedang">Menengah</span>
                    </div>
                    <p style="font-size:12px; color:#475569; line-height:1.5;">Fasilitas masih berfungsi sebagian namun mengalami penurunan kualitas layanan, kekurangan kapasitas, atau keterbatasan akses operasional.</p>
                </div>
                <div class="urgensi-item" style="margin-bottom:0;">
                    <div class="urgensi-head">
                        <strong style="font-size:13px; color:#0A2540;">Skala 1 – 4 (Pemantauan Rutin)</strong>
                        <span class="badge b-rendah">Terjadwal</span>
                    </div>
                    <p style="font-size:12px; color:#475569; line-height:1.5;">Kebutuhan peningkatan sarana penunjang, pemeliharaan berkala, atau pemerataan kelengkapan fasilitas wilayah.</p>
                </div>
            </div>
        </div>

        <!-- 4. TAHAPAN VERIFIKASI & DISPOSISI -->
        <h3 class="reg-section-title">4. Tahapan <span>Verifikasi & Disposisi Sistem</span></h3>
        <div class="flow-grid">
            <div class="flow-card">
                <h4>Tahap 1 • Laporan Diterima</h4>
                <p>Laporan tercatat di sistem dengan nomor tiket resmi dan masuk ke dalam antrean kurasi kurator GAP-OUT.</p>
            </div>
            <div class="flow-card" style="border-left-color:#0066CC;">
                <h4>Tahap 2 • Disposisi Instansi</h4>
                <p>Berkas laporan diteruskan sesuai bidang kewenangan kementerian atau pemerintah daerah yang dituju.</p>
            </div>
            <div class="flow-card" style="border-left-color:#0284C7;">
                <h4>Tahap 3 • Verifikasi Publik</h4>
                <p>Admin memvalidasi kelengkapan bukti lapangan dan memublikasikan laporan ke Database Terbuka GAP-OUT.</p>
            </div>
            <div class="flow-card" style="border-left-color:#38BDF8;">
                <h4>Tahap 4 • Tindak Lanjut Selesai</h4>
                <p>Laporan telah ditindaklanjuti atau resmi masuk dalam agenda perbaikan fasilitas instansi berwenang.</p>
            </div>
        </div>

        <!-- AJAKAN BUAT LAPORAN -->
        <div class="cta-box">
            <div>
                <h4 style="font-size:15px; color:#0A2540; margin-bottom:4px;">Siap Menyampaikan Laporan Ketimpangan Fasilitas?</h4>
                <p style="font-size:13px; color:#334155;">Pastikan detail lokasi dan dokumentasi lapangan sudah disiapkan sesuai ketentuan di atas.</p>
            </div>
            <a href="/laporkan" class="btn-primary" style="padding:11px 20px;">Buat Laporan</a>
        </div>
    </div>
</section>
"""

@regulasi_bp.route("/regulasi")
def regulasi():
    return render_page(REGULASI_HTML, "regulasi")