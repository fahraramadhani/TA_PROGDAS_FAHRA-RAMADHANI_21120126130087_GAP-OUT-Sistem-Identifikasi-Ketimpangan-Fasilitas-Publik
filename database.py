import os
from collections import deque
from datetime import datetime

DAFTAR_TOPIK = [
    {"nama": "Kesehatan", "deskripsi": "Puskesmas pembantu, ketersediaan tenaga medis, dan unit ambulans desa."},
    {"nama": "Pendidikan", "deskripsi": "Akses jalan sekolah, ruang kelas layak, dan sarana belajar wilayah 3T."},
    {"nama": "Infrastruktur", "deskripsi": "Jalan penghubung antardesa, jembatan penyeberangan, dan penerangan jalan."},
    {"nama": "Air & Sanitasi", "deskripsi": "Distribusi air bersih harian, sumber air warga, dan sanitasi permukiman."},
    {"nama": "Transportasi & Akses", "deskripsi": "Keterjangkauan angkutan umum desa, dermaga, dan konektivitas wilayah terpencil."},
    {"nama": "Energi & Listrik", "deskripsi": "Pemerataan jaringan listrik desa, tegangan stabil, dan penerangan umum."},
    {"nama": "Telekomunikasi & Digital", "deskripsi": "Akses sinyal seluler, menara BTS, dan jaringan internet fasilitas layanan publik."},
    {"nama": "Sosial & Kesejahteraan", "deskripsi": "Panti pelayanan sosial, fasilitas disabilitas, dan pusat bantuan warga rentan."},
    {"nama": "Lingkungan & Kebencanaan", "deskripsi": "Drainase pencegah banjir, pengelolaan sampah terpadu, dan jalur evakuasi."},
    {"nama": "Ekonomi & Pasar Rakyat", "deskripsi": "Kelayakan pasar desa, gudang logistik pangan, dan akses distribusi hasil tani."},
]


class Laporan:
    TAHAP_LABELS = {
        1: "Laporan Diterima",
        2: "Disposisi ke Instansi Tujuan",
        3: "Verifikasi & Survei Lapangan",
        4: "Tindak Lanjut Selesai",
    }

    def __init__(
        self,
        tiket,
        pelapor,
        wilayah,
        topik,
        deskripsi,
        urgensi,
        tanggal="01 Des 2026",
        pulau="Jawa",
        provinsi="Jawa Tengah",
        kota="Kab. Semarang",
        kecamatan="",
        kelurahan="",
        alamat="",
        instansi="Kementerian Terkait",
        tahap=3,
        dokumentasi_url=None,
        dokumentasi_tipe=None,
    ):
        self.tiket = tiket
        self.pelapor = pelapor
        self.pulau = pulau
        self.provinsi = provinsi
        self.kota = kota
        self.kecamatan = kecamatan if kecamatan else wilayah
        self.kelurahan = kelurahan
        self.alamat = alamat
        self.wilayah = wilayah if wilayah else f"Kec. {self.kecamatan}, {self.kota}"
        self.topik = topik
        self.deskripsi = deskripsi
        self.urgensi = int(urgensi)
        self.tanggal = tanggal
        self.instansi = instansi
        self.tahap = int(tahap)
        self.dokumentasi_url = dokumentasi_url
        self.dokumentasi_tipe = dokumentasi_tipe

        self.riwayat_progres = [
            f"{tanggal} • Laporan diterima oleh sistem GAP-OUT.",
            f"{tanggal} • Diteruskan ke {self.instansi}.",
        ]
        if self.tahap >= 3:
            self.riwayat_progres.append(f"{tanggal} • Terverifikasi dan masuk dalam Dataset Publik.")
        if self.tahap == 4:
            self.riwayat_progres.append(f"{tanggal} • Intervensi fasilitas telah ditindaklanjuti.")

    def get_prioritas(self):
        if self.urgensi >= 8:
            return "Prioritas Tinggi"
        elif self.urgensi >= 5:
            return "Perlu Penanganan"
        return "Pemantauan Rutin"

    def get_status_progres(self):
        return self.TAHAP_LABELS.get(self.tahap, "Laporan Diterima")

    def get_alamat_lengkap(self):
        bagian = []
        if self.alamat:
            bagian.append(self.alamat)
        if self.kelurahan:
            bagian.append(f"Kel/Desa {self.kelurahan}")
        if self.kecamatan:
            bagian.append(f"Kec. {self.kecamatan}" if not self.kecamatan.startswith("Kec.") else self.kecamatan)
        if self.kota:
            bagian.append(self.kota)
        if self.provinsi:
            bagian.append(f"Prov. {self.provinsi}")
        if self.pulau:
            bagian.append(f"Pulau {self.pulau}")
        return ", ".join(bagian) if bagian else self.wilayah


class DataManager:
    def __init__(self):
        self.antrean_verifikasi = deque()  # QUEUE (FIFO)
        self.riwayat_undo = []             # STACK (LIFO)
        self.pesan_kontak = []
        self.counter = 11

        self.daftar_pengguna = {
            "warga@gapout.id": {
                "nama": "Warga Pelapor",
                "username": "warga",
                "email": "warga@gapout.id",
                "password": "12345",
                "peran": "Masyarakat / Pelapor",
            },
            "kurator@gapout.id": {
                "nama": "Tim Kurasi GAP-OUT",
                "username": "kurator",
                "email": "kurator@gapout.id",
                "password": "12345",
                "peran": "Kurator Data",
            },
        }

        self.dataset = [
            Laporan(
                "GAP-001", "Relawan Timur", "Kec. Pulau Terluar, Kab. Kepulauan Talaud",
                "Kesehatan", "Puskesmas pembantu tanpa dokter tetap dan alat darurat.", 9, "29 Nov 2026",
                pulau="Sulawesi", provinsi="Sulawesi Utara", kota="Kab. Kepulauan Talaud",
                kecamatan="Pulau Terluar", kelurahan="Melonguane", alamat="Jl. Pelabuhan No. 12, RT 02 / RW 01",
                instansi="Kementerian Kesehatan RI (Kemenkes)", tahap=3
            ),
            Laporan(
                "GAP-002", "Warga Lembah", "Kec. Lembah Hijau, Kab. Bandung",
                "Pendidikan", "Akses jalan menuju SD Negeri rusak berat saat musim hujan.", 7, "28 Nov 2026",
                pulau="Jawa", provinsi="Jawa Barat", kota="Kab. Bandung",
                kecamatan="Lembah Hijau", kelurahan="Cibiru Wetan", alamat="Jl. Pendidikan Kp. Sukamaju, RT 04 / RW 03",
                instansi="Kementerian Pendidikan Dasar dan Menengah RI (Kemendikdasmen)", tahap=3
            ),
            Laporan(
                "GAP-003", "Karang Taruna", "Kec. Pesisir Utara, Kab. Demak",
                "Air & Sanitasi", "Distribusi air bersih hanya mengalir 2 kali dalam seminggu.", 8, "28 Nov 2026",
                pulau="Jawa", provinsi="Jawa Tengah", kota="Kab. Demak",
                kecamatan="Pesisir Utara", kelurahan="Sriwulan", alamat="Jl. Tambak Raya Gang 3, RT 01 / RW 05",
                instansi="Kementerian Pekerjaan Umum RI (Kementerian PU)", tahap=4
            ),
            Laporan(
                "GAP-004", "Tim Survei", "Kec. Kota Tengah, Kota Samarinda",
                "Infrastruktur", "Minim lampu penerangan jalan di jalur penghubung antardesa.", 5, "27 Nov 2026",
                pulau="Kalimantan", provinsi="Kalimantan Timur", kota="Kota Samarinda",
                kecamatan="Kota Tengah", kelurahan="Sungai Pinang", alamat="Jl. Poros Samarinda-Bontang Km. 8, RT 06 / RW 02",
                instansi="Kementerian Desa dan PDT RI (Kemendes PDT)", tahap=3
            ),
            Laporan(
                "GAP-005", "Dinas Sosial", "Kec. Bukit Selatan, Kab. Kupang",
                "Sosial & Kesejahteraan", "Ketersediaan unit ambulans sosial dan rumah singgah belum memadai.", 8, "26 Nov 2026",
                pulau="Bali & Nusa Tenggara", provinsi="Nusa Tenggara Timur", kota="Kab. Kupang",
                kecamatan="Bukit Selatan", kelurahan="Oelamasi", alamat="Jl. Timor Raya Km. 36, RT 03 / RW 02",
                instansi="Kementerian Sosial RI (Kemensos)", tahap=3
            ),
            Laporan(
                "GAP-006", "Komunitas Pemuda", "Kec. Wamena, Kab. Jayawijaya",
                "Telekomunikasi & Digital", "Belum tersedia menara pemancar sinyal seluler dan akses internet sekolah.", 9, "25 Nov 2026",
                pulau="Maluku & Papua", provinsi="Papua Pegunungan", kota="Kab. Jayawijaya",
                kecamatan="Wamena", kelurahan="Sinapuk", alamat="Jl. Trikora No. 4, RT 01 / RW 02",
                instansi="Kementerian Komunikasi dan Digital RI (Komdigi)", tahap=3
            ),
            Laporan(
                "GAP-007", "Kelompok Tani", "Kec. Mentawai Selatan, Kab. Kepulauan Mentawai",
                "Transportasi & Akses", "Dermaga penyeberangan antarpulau mengalami kerusakan struktur kayu.", 8, "24 Nov 2026",
                pulau="Sumatera", provinsi="Sumatera Barat", kota="Kab. Kepulauan Mentawai",
                kecamatan="Mentawai Selatan", kelurahan="Tuapejat", alamat="Jl. Raya Tuapejat Km. 2, RT 02 / RW 01",
                instansi="Kementerian Perhubungan RI (Kemenhub)", tahap=3
            ),
            Laporan(
                "GAP-008", "Warga Dusun", "Kec. Nunukan Barat, Kab. Nunukan",
                "Energi & Listrik", "Pasokan listrik desa hanya menyala 12 jam pada malam hari.", 7, "23 Nov 2026",
                pulau="Kalimantan", provinsi="Kalimantan Utara", kota="Kab. Nunukan",
                kecamatan="Nunukan Barat", kelurahan="Binusan", alamat="Jl. Ujang Fatimah, RT 05 / RW 02",
                instansi="Kementerian Energi dan Sumber Daya Mineral RI (Kementerian ESDM)", tahap=3
            ),
            Laporan(
                "GAP-009", "Forum Warga", "Kec. Baleendah, Kab. Bandung",
                "Lingkungan & Kebencanaan", "Saluran drainase utama tersumbat sedimen dan belum tersedia jalur evakuasi banjir.", 8, "22 Nov 2026",
                pulau="Jawa", provinsi="Jawa Barat", kota="Kab. Bandung",
                kecamatan="Baleendah", kelurahan="Andir", alamat="Jl. Raya Banjaran No. 88, RT 03 / RW 04",
                instansi="Kementerian Lingkungan Hidup RI (KLH) / BNPB", tahap=3
            ),
            Laporan(
                "GAP-010", "Paguyuban Pedagang", "Kec. Soe Kota, Kab. Timor Tengah Selatan",
                "Ekonomi & Pasar Rakyat", "Bangunan los pasar rakyat rusak berat dan belum memiliki fasilitas gudang penyimpanan pangan.", 7, "21 Nov 2026",
                pulau="Bali & Nusa Tenggara", provinsi="Nusa Tenggara Timur", kota="Kab. Timor Tengah Selatan",
                kecamatan="Soe Kota", kelurahan="Kampung Baru", alamat="Jl. Gajah Mada No. 19, RT 02 / RW 01",
                instansi="Kementerian Desa dan PDT RI (Kemendes PDT)", tahap=3
            ),
        ]

        self.semua_laporan = list(self.dataset)

    def autentikasi_pengguna(self, identifier, password):
        ident = identifier.lower().strip()
        for user in self.daftar_pengguna.values():
            if (user["email"].lower() == ident or user["username"].lower() == ident) and user["password"] == password:
                return user
        return None

    def registrasi_pengguna(self, nama, username, email, password, peran):
        if not nama or not username or not email or not password:
            return False, "Seluruh kolom pendaftaran wajib diisi."
        email_key = email.lower().strip()
        user_key = username.lower().strip()
        for existing in self.daftar_pengguna.values():
            if existing["email"].lower() == email_key:
                return False, "Alamat email sudah terdaftar. Silakan gunakan Sign In."
            if existing["username"].lower() == user_key:
                return False, "Username sudah digunakan. Pilih username lain."

        user_baru = {
            "nama": nama,
            "username": user_key,
            "email": email_key,
            "password": password,
            "peran": peran,
        }
        self.daftar_pengguna[email_key] = user_baru
        return True, user_baru

    def buat_tiket_baru(self):
        tiket = f"GAP-{self.counter:03d}"
        self.counter += 1
        return tiket

    def tambah_laporan(
        self,
        pelapor,
        pulau,
        provinsi,
        kota,
        kecamatan,
        kelurahan,
        alamat,
        instansi,
        topik,
        deskripsi,
        urgensi,
        tiket=None,
        dokumentasi_url=None,
        dokumentasi_tipe=None,
    ):
        if not tiket:
            tiket = self.buat_tiket_baru()
        tanggal_now = datetime.now().strftime("%d %b %Y")
        wilayah_ringkas = f"Kec. {kecamatan}, {kota}"

        laporan_baru = Laporan(
            tiket=tiket,
            pelapor=pelapor,
            wilayah=wilayah_ringkas,
            topik=topik,
            deskripsi=deskripsi,
            urgensi=urgensi,
            tanggal=tanggal_now,
            pulau=pulau,
            provinsi=provinsi,
            kota=kota,
            kecamatan=kecamatan,
            kelurahan=kelurahan,
            alamat=alamat,
            instansi=instansi,
            tahap=1,
            dokumentasi_url=dokumentasi_url,
            dokumentasi_tipe=dokumentasi_tipe,
        )
        self.semua_laporan.insert(0, laporan_baru)
        self.antrean_verifikasi.append(laporan_baru)
        return tiket

    def hapus_laporan(self, tiket):
        target = next((x for x in self.semua_laporan if x.tiket == tiket), None)
        if not target:
            return False

        if target.dokumentasi_url:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            rel_path = target.dokumentasi_url.lstrip("/").replace("/", os.sep)
            file_path = os.path.join(base_dir, rel_path)
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except OSError:
                    pass

        self.semua_laporan = [x for x in self.semua_laporan if x.tiket != tiket]
        self.dataset = [x for x in self.dataset if x.tiket != tiket]
        self.riwayat_undo = [x for x in self.riwayat_undo if x.tiket != tiket]
        self.antrean_verifikasi = deque(x for x in self.antrean_verifikasi if x.tiket != tiket)
        return True

    def majukan_progres(self, tiket):
        waktu = datetime.now().strftime("%d %b %Y %H:%M")
        for item in self.semua_laporan:
            if item.tiket == tiket and item.tahap < 4:
                item.tahap += 1
                status_baru = item.get_status_progres()
                item.riwayat_progres.append(f"{waktu} • Pembaruan status: {status_baru}.")
                if item.tahap >= 3 and item not in self.dataset:
                    self.dataset.insert(0, item)
                    self.riwayat_undo.append(item)
                    if item in self.antrean_verifikasi:
                        self.antrean_verifikasi.remove(item)
                return item
        return None

    def verifikasi_berikutnya(self):
        if self.antrean_verifikasi:
            item = self.antrean_verifikasi.popleft()
            item.tahap = 3
            waktu = datetime.now().strftime("%d %b %Y %H:%M")
            item.riwayat_progres.append(f"{waktu} • Diverifikasi & dipublikasikan ke Database.")
            if item not in self.dataset:
                self.dataset.insert(0, item)
            self.riwayat_undo.append(item)
            return item
        return None

    def undo_terakhir(self):
        if self.riwayat_undo:
            item = self.riwayat_undo.pop()
            if item in self.dataset:
                self.dataset.remove(item)
                item.tahap = 1
                self.antrean_verifikasi.appendleft(item)
            return item
        return None

    def filter_data(self, keyword="", topik="Semua Topik", prioritas="Semua"):
        kw = keyword.lower().strip()
        hasil = []
        for item in self.dataset:
            cocok_topik = (topik in ["", "Semua Topik"] or item.topik == topik)
            cocok_prio = (prioritas in ["", "Semua"] or item.get_prioritas() == prioritas)
            cocok_kw = (
                not kw
                or kw in item.wilayah.lower()
                or kw in item.deskripsi.lower()
                or kw in item.tiket.lower()
                or kw in item.provinsi.lower()
                or kw in item.instansi.lower()
                or kw in item.topik.lower()
            )
            if cocok_topik and cocok_prio and cocok_kw:
                hasil.append(item)
        return hasil

    def hitung_statistik_grafik(self):
        topik_list = [t["nama"] for t in DAFTAR_TOPIK]
        rata_rata = []
        for t in topik_list:
            skor = [x.urgensi for x in self.dataset if x.topik == t]
            avg = round(sum(skor) / len(skor), 1) if skor else 0
            rata_rata.append(avg)
        return topik_list, rata_rata

    def ringkasan_per_topik(self):
        ringkasan = []
        for idx, t in enumerate(DAFTAR_TOPIK, start=1):
            nama = t["nama"]
            daftar = [x for x in self.dataset if x.topik == nama]
            jumlah = len(daftar)
            rata = round(sum(x.urgensi for x in daftar) / jumlah, 1) if jumlah else 0.0
            tinggi = sum(1 for x in daftar if x.urgensi >= 8)
            ringkasan.append({
                "nomor": f"{idx:02d}",
                "nama": nama,
                "deskripsi": t["deskripsi"],
                "jumlah": jumlah,
                "rata_urgensi": rata,
                "prioritas_tinggi": tinggi,
            })
        return ringkasan


db = DataManager()