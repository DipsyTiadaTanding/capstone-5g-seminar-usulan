# Persiapan Seminar Proposal Capstone

Jumat, 11 Desember 2026. Semua angka di sini diambil dari Usulan v19. Jangan menyebut sesuatu yang belum diuji sebagai sudah berjalan.

## 1. Pembagian slide dan waktu

Berkas yang dipakai: **PPT Seminar Proposal Capstone FINAL.pptx** (36 slide).

Batas waktu dari panitia belum diketahui. Rencana di bawah sekitar 19 menit. Bila batasnya 10 menit, lewati slide 2, 3, 7, 10, 12, 14, 15, 17, 18, 20, 21, 23, 25, 26, 28, 30, 32, 34, 35, 36, sehingga tersisa sekitar 9 menit. Cara loncat saat presentasi: ketik nomor slide lalu Enter.

| No | Slide | Pembicara | Waktu |
|---|---|---|---|
| 1 | Sampul | Dipa | 0:27 |
| 2 | Tim | Dipa | 0:23 |
| 3 | Pokok bahasan | Dipa | 0:21 |
| 4 | Pembatas BAB I | Wahyu | 0:05 |
| 5 | Latar belakang: kuesioner | Wahyu | 0:41 |
| 6 | Latar belakang: Wi-Fi | Wahyu | 0:40 |
| 7 | Latar belakang: open-source | Wahyu | 0:35 |
| 8 | Solusi | Wahyu | 0:34 |
| 9 | Rumusan masalah dan tujuan | Wahyu | 0:33 |
| 10 | Manfaat | Wahyu | 0:23 |
| 11 | Batasan | Wahyu | 0:28 |
| 12 | Pola Capstone | Wahyu | 0:37 |
| 13 | Pembatas BAB II | Wahyu | 0:07 |
| 14 | Tinjauan mutakhir | Wahyu | 0:33 |
| 15 | Posisi Capstone | Wahyu | 0:34 |
| 16 | Arsitektur 5G | Dipa | 0:34 |
| 17 | Fungsi core network | Dipa | 0:30 |
| 18 | Base station (gNB) | Albert | 0:41 |
| 19 | SDR | Albert | 0:32 |
| 20 | Spektrum | Albert | 0:42 |
| 21 | Virtualisasi | Dipa | 0:31 |
| 22 | Registrasi dan sesi data | Dipa | 0:31 |
| 23 | Evaluasi kinerja | Albert | 0:39 |
| 24 | Pembatas BAB III | Dipa | 0:05 |
| 25 | Alur pengerjaan | Dipa | 0:33 |
| 26 | Lokasi | Dipa | 0:28 |
| 27 | Pemilihan komponen | Dipa | 0:37 |
| 28 | Perangkat radio | Albert | 0:30 |
| 29 | Arsitektur sistem | Dipa | 0:51 |
| 30 | Konfigurasi | Albert | 0:38 |
| 31 | Target unjuk kerja | Albert | 0:46 |
| 32 | Variabel uji | Albert | 0:29 |
| 33 | Rencana pengujian | Albert | 0:47 |
| 34 | Risiko | Dipa | 0:39 |
| 35 | Anggaran | Dipa | 0:27 |
| 36 | Jadwal | Dipa | 0:31 |
| 37 | Penutup | Dipa | 0:20 |

Perkiraan total: Dipa 7:48, Wahyu 5:50, Albert 5:44.

## 2. Aturan menjawab

- Yang menjawab adalah pemilik bagiannya:
  - **Dipa:** core network, arsitektur, jadwal, anggaran.
  - **Wahyu:** latar belakang, Wi-Fi, user plane/UPF.
  - **Albert:** radio, SDR, konfigurasi sel, perhitungan, pengujian.
- Jawab singkat dulu dalam satu kalimat, lalu alasan, lalu rujukan ke bab laporan bila ada.
- Bila belum tahu, katakan jujur: "Itu belum kami uji, akan kami pastikan pada fase verifikasi." Jangan mengarang angka.
- Saran penguji dicatat oleh satu orang, yaitu Wahyu, beserta nama penguji dan halaman laporan.

## 3. Pertanyaan yang mungkin muncul

### Umum dan latar belakang (Wahyu)

**Kenapa harus 5G? Bukankah Wi-Fi sudah cukup untuk internet kampus?**
Tujuannya bukan mengganti Wi-Fi. Tujuannya menyediakan wahana belajar seluler. Wi-Fi tidak punya:
- otentikasi SIM,
- fungsi core network (AMF, SMF, UPF),
- interface N2/N3.

Akibatnya mahasiswa tidak bisa menelusuri registrasi, 5G-AKA dan PDU session di Wi-Fi. Perbandingan dengan Wi-Fi hanya pembanding unjuk kerja layanan.

**Data kuesioner hanya 15 orang, apakah representatif?**
Kuesioner itu studi awal untuk mengidentifikasi masalah, bukan generalisasi statistik. Respondennya mahasiswa angkatan 2023–2024. Kuesioner diperkuat dengan dua bukti lain: 5G hanya ada di satu mata kuliah teoretis (Sistem Komunikasi Bergerak, 3 SKS), dan hasil pengukuran Wi-Fi kami sendiri.

**Pengukuran Wi-Fi hanya sekali, di satu titik. Bisa disimpulkan Wi-Fi buruk?**
Tidak, dan kami tidak menyimpulkan itu. Pengukuran 21 Oktober 2026 di Taman Internet Elektro hanya menggambarkan kondisi saat itu:
- RSSI −81 dBm,
- uji TCP berhenti sebelum selesai,
- ping maksimum 611 ms.

Perbandingan resmi dilakukan pada pengujian V8: tiga sesi per jaringan, server yang sama (VM-3), serta lokasi, perangkat dan waktu yang sama.

**Apa kebaruan proyek ini dibanding penelitian sebelumnya?**
Popa et al. (2026) sudah membuktikan bahwa 5G SA open-source bisa berjalan. Yang baru di proyek kami:
- penerapannya di Unud,
- core network berada di data center CVU, sedangkan radio di Bukit Jimbaran, terhubung lewat jaringan antarkampus (N2/N3),
- luarannya diarahkan menjadi wahana belajar beserta dokumentasi yang dapat direplikasi.

**Apa manfaat bagi prodi?**
- Prodi mendapat sistem nyata yang bisa dikembangkan menjadi modul praktikum. Modulnya sendiri di luar lingkup proyek ini.
- Mahasiswa dapat menelusuri prosedur seluler langsung.
- Pengelola TIK mendapat dokumentasi.

### Pemilihan komponen dan arsitektur (Dipa)

**Kenapa Standalone, bukan NSA?**
SA menampilkan seluruh prosedur 5G tanpa jangkar 4G. NSA butuh eNB dan EPC 4G tambahan, jadi lebih mahal dan lebih rumit. Skor matriks: SA 390 dan NSA 280. Skor ini sudah dikoreksi dari naskah awal (380 dan 290) karena SA seharusnya unggul di latensi.

**Kenapa Open5GS, bukan free5GC atau OAI CN5G?**
Open5GS dokumentasinya lengkap dan ringan untuk VM 2 vCore/4 GB, dengan skor 430. Penilaian matriks berasal dari studi literatur dan dokumentasi resmi, dan akan dikonfirmasi bersama pembimbing saat perancangan.

**Bagaimana nilai matriks keputusan ditentukan? Bukankah subjektif?**
Ya, nilai itu penilaian tim. Bobot dan kriteria ditulis terbuka di laporan supaya bisa dikritik dan dikoreksi. Hasil akhirnya dikonfirmasi bersama pembimbing saat perancangan.

**Kenapa base station tidak ditaruh di VM saja?**
Ada tiga alasan:
- USB passthrough SDR ke VM terbatas.
- SDR harus berada dekat antena dan pengguna, bukan di ruang server.
- Mengirim sinyal radio mentah ke server butuh sekitar 550–740 Mbps per arah dengan waktu ketat yang tidak bisa dijamin jalur antarkampus.

Jadi lapisan fisik ada di PC lab Bukit, sedangkan core network ada di VM.

**Apakah VM 2 vCore / 4 GB cukup?**
Untuk fungsi control plane Open5GS dengan sedikit pengguna, kebutuhannya kecil. Meski begitu, penambahan sumber daya dan port sudah diajukan resmi lewat prodi ke Direktorat Transformasi Digital. Kecukupannya akan dibuktikan pada fase verifikasi.

**Apa status VM sekarang?**
Uji 2 Desember 2026 dari Wi-Fi kampus menunjukkan:
- ping ke ketiga VM berhasil tanpa paket hilang,
- port 22 terbuka.

Yang **belum** diuji: login SSH, port SCTP 38412 (N2) dan UDP 2152 (N3). Jangan mengklaim lebih dari itu.

**Bagaimana kalau port antarkampus ditutup?**
Surat resmi diajukan ke Direktorat. Keterjangkauan port diuji pada fase verifikasi, sebelum implementasi radio.

**Keamanan data pelanggan (kunci K, OPc)?**
Kredensial kartu SIM disimpan terpisah dari repositori publik. Pada pengujian V6 kami memeriksa dua hal lewat capture Wireshark di N2: otentikasi tidak pernah gagal, dan SUPI serta pesan NAS tidak terbaca.

**Anggarannya dari mana dan kenapa SDR paling mahal?**
- Rinciannya ada di slide anggaran dan Lampiran C laporan.
- Total Rp7.792.461, dari Hibah Penelitian Fundamental Unud.
- LibreSDR Rp5.400.000 karena itu satu-satunya perangkat radio.
- VM, PC lab, smartphone dan perangkat lunak memakai aset kampus (Rp0).
- Ongkir dan bea impor belum dihitung.
- Kartu SIM sudah tersedia.

### User plane (Wahyu)

**Apa fungsi UPF?**
UPF membuka tunnel GTP-U dari base station (N3), lalu meneruskan data pengguna ke jaringan eksternal (N6) lewat NAT. Alamat perangkat diambil dari blok 10.45.0.0/16.

**Kenapa MTU dipermasalahkan?**
Tunnel GTP-U menambah panjang paket. Jika MTU tidak disesuaikan, paket terfragmentasi atau dibuang. MTU ditetapkan setelah uji jalur antarkampus.

**VM-2 bisa akses internet keluar?**
Akses keluar termasuk yang diajukan ke Direktorat. Status saat ini belum diuji.

### Radio, SDR dan pengujian (Albert)

**Kenapa LibreSDR, bukan USRP B210 asli?**
- LibreSDR B220 Mini memakai transceiver yang sama dengan B210, yaitu AD9361 (70 MHz–6 GHz, kanal sampai 56 MHz), tetapi harganya jauh lebih rendah.
- FPGA-nya XC7A200T, dengan USB 3.0 dan masukan acuan 10 MHz/PPS.
- Skor matriks: 485.

**LibreSDR bukan produk resmi. Apa risikonya?**
- Datasheet resmi belum ditemukan. Sumber terdekat adalah panduan penjual (Quick start guide B210/B220mini).
- Laporan pemakaiannya dengan srsRAN baru berasal dari forum pengguna, bukan publikasi ilmiah.
- Karena itu ada fase verifikasi perangkat sebelum implementasi.
- Kalau ditanya cara mengujinya: kami memasang firmware khusus B220 Mini dari komunitas, lalu memeriksa apakah PC mengenali perangkatnya.

**B210 Mini dan B220 Mini sama?**
Tidak. Perbedaannya:

| | B210 Mini | B220 Mini (milik kami) |
|---|---|---|
| FPGA | XC7A100T | XC7A200T |
| Transceiver | AD9363 | AD9361 |
| Rentang frekuensi | 325 MHz–3,8 GHz | 70 MHz–6 GHz |
| Lebar kanal | sampai 20 MHz | sampai 56 MHz |

Firmware keduanya tidak bisa ditukar.

**Bagaimana kalau ponsel tidak menemukan sel karena osilator kurang tepat?**
Pengujian dimulai dengan osilator internal. Jika sel tidak terlihat, dipakai acuan 10 MHz atau GPSDO. GPSDO tidak dianggarkan dan hanya dibeli bila perlu. Di forum srsRAN pernah ada kasus B220 yang butuh GPSDO.

**Bagaimana kalau smartphone tidak mau tersambung?**
Jalur cadangannya modem 5G SIM8262E-M2 atau UERANSIM. Core network dan user plane bisa diuji dengan UERANSIM tanpa menunggu radio.

**Kenapa n78 3,5 GHz? Bagaimana izin frekuensinya?**
n78 didukung SDR dan smartphone. Pita ISM tidak bisa dipindai modem 5G komersial. Uji dilakukan di dalam ruangan dengan Tx gain rendah dan atenuator 30 dB, dan izinnya dikonfirmasi bersama pembimbing sebelum memancar. Jangan mengklaim izin sudah ada.

**Kenapa 20 MHz dan 1 layer, bukan 100 MHz MIMO?**
Pilihan ini menekan beban prosesor dan sample rate (sekitar 23 juta sample/s per kanal), jauh di bawah batas USB 3.0. MIMO dan beamforming berada di luar batasan proyek.

**Dari mana target > 30 Mbps?**
- Peak data rate teoretis 57,3 Mbps, dengan asumsi: 1 layer, 64-QAM, 51 RB, porsi downlink 0,7.
- Target > 30 Mbps setara ≥ 1,5 bit/s/Hz, dengan margin sekitar 47%.
- Pembanding: USRP B210 rata-rata 28 Mbps downlink di 20 MHz (Stoian et al., 2026).

**Dari mana target RTT < 35 ms?**
Dari pembanding Split-8 n78 20 MHz sebesar 32,87 ms. Yang diukur adalah RTT segmen 5G: 1.000 paket × 3 sesi.

**Kenapa hasil tidak dibandingkan langsung dengan 5G operator?**
Lebar pita kami hanya 20 MHz, jadi hasil juga dilaporkan sebagai efisiensi spektral (bit/s/Hz) supaya adil.

**Target V1 dan V7 kok "ditetapkan saat perancangan"?**
- V1 (waktu registrasi) belum punya pembanding yang setara, sehingga targetnya ditetapkan saat perancangan.
- V7: rencana awalnya ketersediaan 99% selama 24 jam, yaitu toleransi henti sekitar 14,4 menit. Angka final ditetapkan saat perancangan.

## 4. Persiapan terakhir

**Hari ini, 10 Desember:**

1. Tanya panitia: batas waktu presentasi, dan apakah laptop atau proyektor disediakan.
2. Latihan penuh sekali sambil direkam dan dicatat waktunya.
3. Latihan tanya jawab. Satu orang menjadi penguji dan memilih pertanyaan dari bagian 3. Jawaban sekitar 30 detik.
4. Buka PPT di laptop yang akan dipakai, pastikan tampilannya benar.

**Besok, 11 Desember, yang dibawa:**

- PPT FINAL dan cadangan PDF di flashdisk dan HP.
- Laporan v19.
- Pena dan kertas untuk mencatat saran.

## 5. Yang tidak boleh diklaim saat seminar

- Sistem sudah berjalan atau sudah tersambung. Belum ada yang diimplementasikan.
- Login SSH, port 38412/2152 atau internet VM sudah berfungsi. Semuanya belum diuji.
- Izin frekuensi 3,5 GHz sudah ada.
- LibreSDR punya datasheet resmi.
- Perangkat kami USRP B200mini. Yang benar: LibreSDR B220 Mini.

## 6. Naskah tiap slide

Naskah ini sama dengan catatan pembicara di PPT. Sampaikan dengan bahasa sendiri, jangan dibaca.

**Slide 1, Sampul (Dipa)**
Selamat pagi/siang Bapak/Ibu penguji dan pembimbing. Kami dari tim Capstone Project Program Studi Teknik Elektro. Judul usulan kami adalah Rancang Bangun Sistem Layanan Mobile Broadband Kampus sebagai Wahana Pemahaman Praktis Teknologi Seluler di Program Studi Teknik Elektro Universitas Udayana. Intinya, kami mengusulkan jaringan seluler 5G privat di kampus yang dibangun dari perangkat lunak open-source, supaya mahasiswa bisa mempelajari teknologi seluler secara langsung.

**Slide 2, Tim (Dipa)**
Kami bertiga. Dari kiri: Albertus Riko Jannesta, NIM 2305541011, dibimbing Pak Dewa Made Wiharta dan Ibu Garnita Darmaputri. Di tengah Putu Wahyu Ari Wiratama, NIM 2305541005, dibimbing Pak Nyoman Putra Sastra dan Pak Dewa Made Wiharta. Lalu saya, I Made Danadipa Ekawan Putra, NIM 2305541052, dibimbing Ibu Garnita Darmaputri dan Pak Nyoman Putra Sastra.

**Slide 3, Pokok bahasan (Dipa)**
Presentasi ini terbagi menjadi tiga bab. BAB I Pendahuluan berisi latar belakang, rumusan masalah, tujuan, manfaat, dan batasan. BAB II Tinjauan Pustaka berisi penelitian terdahulu dan landasan teori jaringan 5G. BAB III Metode Pengerjaan berisi alur, pemilihan komponen, rancangan sistem, pengujian, dan jadwal. BAB I akan disampaikan oleh Wahyu.

**Slide 4, Pembatas BAB I (Wahyu)**
Masuk ke BAB I, yaitu alasan kampus perlu jaringan 5G sendiri.

**Slide 5, Latar belakang: kuesioner (Wahyu)**
Di prodi, 5G baru dibahas di mata kuliah teori Sistem Komunikasi Bergerak, ditambah kuliah tamu. Kami menyebar kuesioner awal ke 15 mahasiswa Teknik Elektro konsentrasi Telekomunikasi Multimedia angkatan 2023 dan 2024, mulai 10 Oktober 2026. Hasilnya terlihat di slide: 86,7 persen menilai pembelajaran jaringan didominasi teori dan simulasi, 80 persen kurang percaya diri mengonfigurasi perangkat jaringan langsung, dan 80 persen menilai testbed 5G mandiri mendesak hingga sangat mendesak. Satu ikon mewakili satu responden. Akses ke jaringan 5G operator juga sulit, sehingga muncul skill gap antara lulusan dan kebutuhan industri. Ini data awal, bukan generalisasi.

**Slide 6, Latar belakang: Wi-Fi (Wahyu)**
Kami juga mengukur Wi-Fi kampus di Taman Internet Elektro pada 21 Oktober 2026. Grafik kiri menunjukkan latensi ping: median 6 milidetik, rata-rata 49 milidetik, tetapi maksimumnya melonjak sampai 611 milidetik. Sinyal Wi-Fi 5 GHz yang tersambung hanya minus 81 dBm, tergolong lemah. Uji UDP mendapat 9,33 Mbps dengan packet loss 0,036 persen. Di kanan ada tiga temuan: jaringannya padat karena 25 access point berebut pita 2,4 GHz, uji kirim data TCP berhenti sebelum selesai, dan yang paling penting, Wi-Fi bukan seluler, sehingga tidak ada kartu SIM, registrasi, dan core network untuk dipelajari.

**Slide 7, Latar belakang: open-source (Wahyu)**
Kabar baiknya, jaringan 5G utuh kini bisa dibangun dengan perangkat lunak open-source. Rantainya terlihat di slide: smartphone 5G sebagai perangkat pengguna, SDR sebagai radio yang bisa diprogram, base station berupa software, core network sebagai pusat kendali, lalu internet. Ini sudah terbukti. Campus5G menjalankannya pada skala kampus (Ferguson dkk., 2025), dan versi dengan SDR juga berhasil (Popa dkk., 2026; Stoian dkk., 2026). Yang belum ada di prodi kita adalah sistem 5G fisik untuk praktik registrasi, sesi data, dan pengukuran pada perangkat nyata.

**Slide 8, Solusi (Wahyu)**
Karena itu kami mengusulkan jaringan 5G Standalone privat yang dioperasikan mahasiswa. Di Kampus Bukit Jimbaran ada smartphone, SDR, dan PC gNB. Di data center CVU Kampus Sudirman ada control plane dan user plane core network. Keduanya terhubung lewat jaringan kampus. Ada tiga sifat utamanya. Nyata, karena smartphone 5G tersambung dengan kartu SIM yang kami program sendiri. Terbuka, karena setiap prosedur, log, dan parameter bisa dilihat dan diubah. Terjangkau, karena memakai server kampus, perangkat lunak open-source, dan SDR berharga terjangkau.

**Slide 9, Rumusan masalah dan tujuan (Wahyu)**
Ada tiga rumusan masalah, masing-masing dijawab satu tujuan di kanan. Pertama, bagaimana rancang bangun sistemnya; tujuannya merancang dan membangun jaringan privat berbasis perangkat lunak core network dan RAN. Kedua, bagaimana mengintegrasikan core network, base station, SDR, dan UE; tujuannya agar pengguna bisa registrasi, membentuk sesi data, dan mengakses jaringan eksternal. Ketiga, bagaimana unjuk kerjanya, yaitu throughput, latensi, packet loss, dan efisiensi spektral, dibandingkan Wi-Fi kampus dan nilai teoretis 5G; tujuannya mengukur dan memvalidasinya terhadap target.

**Slide 10, Manfaat (Wahyu)**
Hasilnya bermanfaat bagi empat pihak. Mahasiswa mendapat sistem nyata untuk dipelajari langsung, tidak terbatas teori dan simulasi. Program studi mendapat sistem yang bisa dikembangkan menjadi dasar modul praktikum berikutnya. Pengelola TIK mendapat dokumentasi arsitektur dan konfigurasi sebagai acuan jaringan privat. Kampus lain bisa memakai panduan dan catatan kendala kami untuk membangun sistem serupa.

**Slide 11, Batasan (Wahyu)**
Fokus kami prototype 5G SA skala laboratorium. Yang dikerjakan: jaringan 5G SA privat, smartphone 5G dengan cadangan modem dan simulator, uji dalam ruangan dengan daya pancar rendah, seluruh perangkat lunak open-source, dalam dua semester akademik. Yang tidak dikerjakan: edge computing dan network slicing, beamforming dan MIMO precoding, handover antarlokasi, serta modul praktikum dan buku panduan operasional. Luarannya prototype jaringan beserta dokumentasi arsitektur, konfigurasi, dan deployment.

**Slide 12, Pola Capstone (Wahyu)**
Pola Capstone kami adalah pengembangan perangkat lunak dan sistem tertanam, dengan tiga bagian kerja. Core network dikerjakan Dipa di VM-1 dengan database pelanggan, untuk registrasi, otentikasi kartu SIM, dan pembentukan sesi data. User plane dikerjakan saya, Wahyu, di VM-2 dengan fungsi UPF, untuk meneruskan data pengguna dari base station ke internet. Radio dan pengukuran dikerjakan Albert dengan PC Linux, SDR, software base station, dan server ukur VM-3. Ketiganya digabung menjadi satu prototype jaringan 5G SA privat di kampus, lengkap dengan dokumentasi deployment dan repository konfigurasi.

**Slide 13, Pembatas BAB II (Wahyu)**
Masuk ke BAB II Tinjauan Pustaka: apa yang sudah terbukti, dan teori yang kami pakai.

**Slide 14, Tinjauan mutakhir (Wahyu)**
Tabel ini merangkum enam penelitian terdahulu. Ferguson dkk. memakai radio kelas komersial. Popa dkk. memakai SDR kelas atas dan belum memakai smartphone. Nurakhov dan Marlambekov hanya mengemulasi radio. Stoian dkk. membandingkan SDR USB dengan radio komersial, tetapi belum ada pembanding Wi-Fi. Pineda dkk. murni emulasi di VM. Rafi dkk. mengukur 5G operator yang masih NSA dengan core 4G. Baris terakhir adalah rencana kami: mode SA, radio fisik, smartphone, skala kampus, dengan SDR terjangkau dan pembanding Wi-Fi.

**Slide 15, Posisi Capstone (Wahyu)**
Dari tabel tadi ada tiga celah yang kami isi bersamaan. Biaya: penelitian terdahulu memakai radio komersial atau SDR kelas atas, kami memakai SDR USB yang lebih terjangkau dan mencakup pita 5G. Pembanding: belum ada yang membandingkan 5G privat dengan Wi-Fi kampus di lokasi yang sama, kami mengukur keduanya di lokasi, perangkat, dan waktu yang sama. Pembelajaran: dokumentasi sebagai sarana belajar di Indonesia masih terbatas, kami membuat dokumentasi yang bisa diulang mahasiswa dari awal. Selanjutnya landasan teori oleh Dipa.

**Slide 16, Arsitektur 5G (Dipa)**
Ada dua mode 5G. Di kanan, Non-Standalone atau NSA: base station 5G masih menumpang core 4G atau EPC, sehingga prosedur core 5G tidak tampak. Di kiri, Standalone atau SA: UE terhubung ke gNB, lalu ke AMF lewat N2. Data mengalir dari gNB ke UPF lewat N3, lalu ke internet lewat N6. SMF mengendalikan UPF lewat N4. Di atasnya ada fungsi pendukung NRF, AUSF, UDM, dan UDR. Karena SA memakai core 5G sendiri, seluruh prosedur 5G bisa dipelajari. Sumbernya 3GPP.

**Slide 17, Fungsi core network (Dipa)**
Core network adalah pusat kendali jaringan seluler. Tugasnya menentukan siapa yang boleh terhubung, membuatkan sesi data, lalu meneruskan data pengguna ke internet. Di 5G, tugas itu dibagi ke beberapa fungsi. AMF mengurus registrasi dan otentikasi perangkat. SMF membuat sesi data dan memberi alamat IP. UPF meneruskan data pengguna ke internet. AUSF memeriksa keaslian kartu SIM. UDM dan UDR menyimpan data pelanggan. NRF mencatat semua fungsi supaya bisa saling menemukan.

**Slide 18, Base station (gNB) (Albert)**
Base station atau gNB menghubungkan smartphone ke core network dan mengatur jadwal pengiriman data, dan sekarang bisa berupa software di PC. Jarak subcarrier dihitung 15 kHz kali 2 pangkat mu; makin lebar jaraknya, makin pendek slot waktunya, contohnya 30 kHz dengan mu sama dengan 1. Resource block adalah satuan pembagian frekuensi berisi 12 subcarrier; pada kanal 20 MHz ada 51 resource block. Pada TDD, downlink dan uplink bergantian di kanal yang sama, biasanya porsi downlink lebih besar. Modulasi makin tinggi saat sinyal makin baik: 64-QAM membawa 6 bit dan 256-QAM 8 bit per simbol.

**Slide 19, SDR (Albert)**
SDR atau software-defined radio adalah radio yang fungsinya diatur oleh software. Alurnya di slide: antena mengirim dan menerima, RF front-end menguatkan dan memfilter, ADC dan DAC mengubah analog ke digital, FPGA mengolah sinyal awal, lalu PC menjalankan software base station. Ada tiga sifat penting. Frekuensinya fleksibel, satu perangkat bisa dipakai di banyak pita. Lebar pitanya bisa diatur sesuai kanal 5G. Dan terjangkau untuk riset, karena fungsi radio bisa diubah tanpa mengganti perangkat keras.

**Slide 20, Spektrum (Albert)**
Spektrum 5G terbagi tiga. Low-band di bawah 1 GHz jangkauannya paling luas dan mudah menembus gedung, tetapi kanalnya sempit sehingga kapasitasnya kecil. Mid-band sekitar 1 sampai 6 GHz menjadi kompromi jangkauan dan kapasitas, kanalnya bisa puluhan hingga 100 MHz. High-band atau mmWave di atas 24 GHz kapasitasnya sangat besar, tetapi jangkauannya pendek dan mudah terhalang. Low-band dan mid-band termasuk FR1, high-band termasuk FR2. Prinsipnya, makin tinggi frekuensi, makin lebar kanal tetapi makin pendek jangkauannya. Untuk riset nonkomersial, izin spektrum bisa diajukan tersendiri sesuai Permenkominfo Nomor 7 Tahun 2021. Pita yang kami pilih dibahas di BAB III.

**Slide 21, Virtualisasi (Dipa)**
Virtualisasi membagi satu server fisik menjadi beberapa mesin virtual yang terpisah. Susunannya dari bawah: server fisik, hypervisor, lalu sistem operasi Linux di setiap VM. Di contoh ini VM-1 menjalankan control plane core network, VM-2 user plane atau UPF, dan VM-3 server pengukuran. Keuntungannya hemat server fisik, mudah dicadangkan, dan fungsinya saling terpisah. Radio tidak bisa di VM karena SDR harus terhubung langsung ke PC lewat USB dan berada dekat lokasi pengujian.

**Slide 22, Registrasi dan sesi data (Dipa)**
Sebelum terhubung ke internet, smartphone melewati tiga tahap, seperti diagram di kiri. Pertama registrasi: setelah koneksi radio, smartphone meminta masuk ke jaringan lewat base station. Kedua otentikasi: core network memeriksa apakah kartu SIM terdaftar dengan 5G-AKA, dan pemeriksaannya dua arah, lalu registrasi diterima. Ketiga PDU session: smartphone meminta sesi data, SMF membuat sesi, UPF menyiapkan jalur, base station menyiapkan radio, barulah data mengalir ke internet. Proses inilah yang tidak ada di Wi-Fi.

**Slide 23, Evaluasi kinerja (Albert)**
Throughput 5G ditentukan lebar pita, modulasi, dan jumlah layer. Menurut perhitungan 3GPP, kanal 20 MHz dengan satu layer mencapai 57,3 Mbps pada 64-QAM dan 76,4 Mbps pada 256-QAM. Hasil ukur nyata dengan SDR sejenis lebih rendah, sekitar 28 Mbps (Stoian dkk., 2026). Tiga faktor di bawah: kanal lebih lebar berarti throughput lebih besar, modulasi lebih tinggi membawa lebih banyak bit, dan pada TDD waktu kanal dibagi dengan uplink. Efisiensi spektral dihitung dari throughput dibagi lebar pita, dalam bit per detik per hertz. Contoh di atas memakai porsi downlink 70 persen.

**Slide 24, Pembatas BAB III (Dipa)**
Masuk ke BAB III Metode Pengerjaan: bagaimana sistem dirancang, dibangun, dan diuji.

**Slide 25, Alur pengerjaan (Dipa)**
Pengerjaan dibagi enam fase berurutan. Satu, identifikasi masalah, hasilnya rumusan masalah. Dua, studi literatur dan standar, hasilnya landasan dan target. Tiga, perancangan dan spesifikasi, hasilnya spesifikasi sistem. Empat, verifikasi perangkat, hasilnya laporan verifikasi. Lima, implementasi bertahap, hasilnya sistem terintegrasi. Enam, pengujian dan pelaporan, hasilnya laporan akhir. Fase lima dimulai dari bagian tanpa radio: core network, lalu user plane, baru radio, supaya sumber gangguan mudah dicari. Bila desain belum disetujui atau integrasi gagal, kami perbaiki dan ulangi.

**Slide 26, Lokasi (Dipa)**
Pengerjaan berlangsung di dua kampus yang terhubung jaringan. Di Kampus Bukit Jimbaran, seperti foto Laboratorium Sistem Komunikasi ini, ada radio berupa PC Linux dan perangkat SDR, sekaligus lokasi pembanding Wi-Fi. Di Kampus Sudirman, data center CVU, ada core network dan server ukur berupa tiga VM di VMware ESXi. PC di Kampus Bukit tersambung lewat kabel LAN, bukan Wi-Fi, agar hasil ukur 5G tidak terpengaruh.

**Slide 27, Pemilihan komponen (Dipa)**
Setiap komponen dipilih lewat matriks berbobot dengan skor maksimum 500, dari studi literatur dan dokumentasi resmi. Titik biru adalah pilihan kami, titik abu-abu alternatifnya. Mode 5G: Standalone 390, NSA 280. Core network: Open5GS 430, dibanding free5GC 370 dan OAI CN5G 300. RAN: srsRAN Project 445, dibanding OAI gNB 300. Perangkat SDR: LibreSDR B220 Mini 485, dibanding USRP N310 atau N320 335 dan RU komersial 195. Spektrum: pita n78 460, dibanding ISM 310 dan n258 175. n78 unggul karena termasuk mid-band dan didukung SDR serta smartphone 5G.

**Slide 28, Perangkat radio (Albert)**
Perangkat radio yang kami pilih adalah LibreSDR B220 Mini, seperti di foto. Rentang frekuensinya 70 MHz sampai 6 GHz, jadi mencakup pita 5G n78. Lebar pita maksimumnya 56 MHz, kami memakai 20 MHz. Ada dua kanal kirim dan dua kanal terima, dan langsung tersambung ke PC lab lewat USB 3.0. Rancangannya mengacu pada USRP B210 yang sudah banyak dipakai dalam penelitian. Perangkat kami uji lebih dulu sebelum dipakai di jaringan.

**Slide 29, Arsitektur sistem (Dipa)**
Ini arsitektur lengkapnya. Di data center CVU ada VM-1 control plane dengan Open5GS dan data pelanggan, VM-2 user plane dengan UPF sebagai jalur ke internet lewat N6, dan VM-3 server ukur untuk uji kecepatan dan monitoring. VM-1 mengendalikan VM-2 lewat N4 dengan protokol PFCP di UDP 8805. Di Laboratorium Kampus Bukit ada PC gNB yang menjalankan srsRAN di Ubuntu, tersambung ke LibreSDR B220 Mini lewat USB 3.0, lalu lewat radio n78 ke smartphone 5G dengan SIM terprogram; atenuator 30 dB dipasang bila perlu. Sinyal kontrol dari PC gNB ke VM-1 lewat N2 dengan NGAP di SCTP 38412, dan data pengguna ke VM-2 lewat N3 dengan GTP-U di UDP 2152. Kedua kampus tersambung lewat jaringan kampus dengan kabel LAN.

**Slide 30, Konfigurasi (Albert)**
Satu set parameter dipakai sama di semua komponen: mode Standalone pada pita n78 TDD, frekuensi tengah 3540 MHz, bandwidth 20 MHz, jarak subcarrier 30 kHz, satu layer antena tanpa MIMO, kode jaringan uji PLMN 001/01, alamat IP perangkat 10.45.0.0/16, dan spesifikasi tiap VM 2 vCore, 4 GB RAM, dan 30 GB. Kalau satu parameter saja berbeda antara core network dan base station, smartphone gagal tersambung. Perangkat ujinya smartphone 5G yang mendukung pita n78 dan mode Standalone. Cadangannya modem 5G atau simulator UERANSIM bila smartphone tidak dapat tersambung.

**Slide 31, Target unjuk kerja (Albert)**
Target diturunkan dari teori dan implementasi sejenis, dibandingkan juga dengan Wi-Fi kampus. Throughput downlink lebih dari 30 Mbps; teorinya 57,3 Mbps, implementasi sejenis dengan B210 28 Mbps, Wi-Fi kampus 9,33 Mbps. Latensi segmen 5G kurang dari 35 milidetik; implementasi sejenis 32,87 milidetik, Wi-Fi rata-rata 49 dan maksimum 611 milidetik. Packet loss kurang dari 0,1 persen, sesuai acuan 3GPP, Wi-Fi 0,036 persen. Efisiensi spektral minimal 1,5 bit per detik per hertz; teorinya sekitar 2,9 dan implementasi sejenis sekitar 1,4. Latensi segmen 5G dihitung dari RTT total smartphone ke VM-3 dikurangi RTT jalur LAN antarkampus dari PC gNB ke VM-3. Target waktu registrasi dan ketersediaan ditetapkan saat perancangan.

**Slide 32, Variabel uji (Albert)**
Variabel bebas, yang kami ubah: protokol TCP dan UDP, modulasi 64-QAM dan 256-QAM, pola downlink dan uplink TDD, jumlah perangkat 1 sampai 3, serta atenuator dengan dan tanpa. Variabel terikat, yang kami amati: waktu registrasi, throughput, latensi, packet loss, serta keamanan dan ketersediaan. Variabel kontrol, yang dijaga tetap: frekuensi 3540 MHz, bandwidth 20 MHz, identitas jaringan, spesifikasi VM dan PC, serta versi software dan gain SDR.

**Slide 33, Rencana pengujian (Albert)**
Ada delapan pengujian. V1 waktu registrasi, 10 kali. V2 throughput dan efisiensi spektral, target lebih dari 30 Mbps dan minimal 1,5 bit per detik per hertz, 5 kali per konfigurasi. V3 latensi, rata-rata di bawah 35 milidetik, 1.000 paket kali 3 sesi. V4 packet loss di bawah 0,1 persen dengan 10.000 paket. V5 perangkat simultan, semua harus bisa registrasi dan mengirim data, 3 kali. V6 otentikasi dan kerahasiaan, semua berhasil dan identitas tidak terbaca, 20 percobaan dengan 3 tangkapan data. V7 ketersediaan layanan selama 24 jam. V8 perbandingan dengan Wi-Fi, targetnya lebih konsisten pada kondisi setara, 3 sesi per jaringan. Target V1 dan V7 ditetapkan saat perancangan.

**Slide 34, Risiko (Dipa)**
Ada lima risiko utama beserta mitigasinya. Port antarkampus tertutup: kami ajukan surat resmi ke Direktorat Transformasi Digital, lalu uji port. Smartphone tidak tersambung: cadangannya modem 5G atau simulator UERANSIM. Frekuensi SDR kurang akurat: diuji dulu, dan ditambah sumber clock eksternal bila perlu. SDR terlambat datang: core network diuji lebih dulu dengan simulator UERANSIM. Izin pita 3,5 GHz: uji dalam ruangan dengan daya rendah dan dikonfirmasi ke pembimbing. Dari sisi keandalan, layanan dirancang pulih otomatis dan dipantau berkala. Dari sisi keamanan, data rahasia kartu SIM disimpan terpisah dan tidak dipublikasikan.

**Slide 35, Anggaran (Dipa)**
Total biaya Rp7.792.461, sebagian besar untuk SDR. Rinciannya: LibreSDR B220 Mini Rp5.400.000, kartu SIM sysmoISIM-SJA5 sepuluh kartu Rp1.856.400 dan kartunya sudah tersedia, kabel koaksial RG316 isi lima Rp317.950, dan atenuator VAT-30+ 30 dB Rp218.111. VM, PC lab, smartphone, dan perangkat lunak open-source memakai aset kampus, jadi Rp0. Antena, modem 5G, dan sumber clock eksternal dibeli bila perlu. Sumber dananya Hibah Penelitian Fundamental Unud.

**Slide 36, Jadwal (Dipa)**
Pekerjaan direncanakan selesai dalam 27 minggu. Identifikasi masalah 2 minggu, studi literatur 3 minggu, perancangan dan spesifikasi 3 minggu, verifikasi perangkat 2 minggu. Implementasi yang berwarna biru tua: core network 3 minggu, user plane 2 minggu, dan radio 4 minggu. Lalu pengujian dan pengambilan data 4 minggu, serta analisis, laporan, dan seminar 4 minggu. Kartu SIM sudah tersedia, dan pemesanan SDR diproses lebih awal agar paralel dengan implementasi VM-1 dan VM-2.

**Slide 37, Penutup (Dipa)**
Sebagai penutup, kami mengusulkan jaringan 5G privat yang bisa dibangun, diukur, dan dipelajari langsung oleh mahasiswa Teknik Elektro Udayana. Kami mohon masukan dan arahan Bapak/Ibu penguji. Untuk tanya jawab, Dipa menjawab bagian core network, Wahyu latar belakang dan user plane, dan Albert radio serta pengujian. Terima kasih.
