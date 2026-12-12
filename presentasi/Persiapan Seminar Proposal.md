# Persiapan Seminar Proposal Capstone

Jumat, 11 Desember 2026. Semua angka di sini diambil dari Usulan v19. Jangan menyebut sesuatu yang belum diuji sebagai sudah berjalan.

## 1. Pembagian slide dan waktu

Berkas yang dipakai: **PPT Seminar Proposal Capstone FINAL.pptx** (36 slide).

Batas waktu dari panitia belum diketahui. Rencana di bawah sekitar 19 menit. Bila batasnya 10 menit, lewati slide 2, 3, 7, 10, 12, 14, 15, 17, 18, 20, 21, 23, 25, 26, 28, 30, 32, 34, 35, 36, sehingga tersisa sekitar 9 menit. Cara loncat saat presentasi: ketik nomor slide lalu Enter.

| No | Slide | Pembicara | Waktu |
|---|---|---|---|
| 1 | Sampul | Dipa | 0:30 |
| 2 | Tim | Dipa | 0:15 |
| 3 | Pokok bahasan | Dipa | 0:10 |
| 4 | Pembatas BAB I | Wahyu | 0:05 |
| 5 | Latar belakang: kuesioner | Wahyu | 0:50 |
| 6 | Latar belakang: Wi-Fi | Wahyu | 0:45 |
| 7 | Latar belakang: open-source | Wahyu | 0:40 |
| 8 | Solusi | Wahyu | 0:35 |
| 9 | Rumusan masalah dan tujuan | Wahyu | 0:40 |
| 10 | Manfaat | Wahyu | 0:20 |
| 11 | Batasan | Wahyu | 0:30 |
| 12 | Pola Capstone | Wahyu | 0:30 |
| 13 | Pembatas BAB II | Wahyu | 0:05 |
| 14 | Tinjauan mutakhir | Wahyu | 0:45 |
| 15 | Posisi Capstone | Wahyu | 0:35 |
| 16 | Arsitektur 5G | Dipa | 0:45 |
| 17 | Fungsi core network | Dipa | 0:35 |
| 18 | Base station (gNB) | Albert | 0:35 |
| 19 | SDR | Albert | 0:40 |
| 20 | Spektrum | Albert | 0:35 |
| 21 | Virtualisasi | Dipa | 0:25 |
| 22 | Registrasi dan sesi data | Dipa | 0:45 |
| 23 | Evaluasi kinerja | Albert | 0:40 |
| 24 | Pembatas BAB III | Dipa | 0:05 |
| 25 | Alur pengerjaan | Dipa | 0:35 |
| 26 | Lokasi | Dipa | 0:25 |
| 27 | Pemilihan komponen | Dipa | 0:40 |
| 28 | Perangkat radio | Albert | 0:30 |
| 29 | Arsitektur sistem | Dipa | 0:50 |
| 30 | Konfigurasi | Albert | 0:30 |
| 31 | Target unjuk kerja | Albert | 0:40 |
| 32 | Variabel uji | Albert | 0:20 |
| 33 | Rencana pengujian | Albert | 0:45 |
| 34 | Risiko | Dipa | 0:35 |
| 35 | Anggaran | Dipa | 0:25 |
| 36 | Jadwal | Dipa | 0:20 |
| 37 | Penutup | Dipa | 0:15 |

Perkiraan total: Dipa 7:35, Wahyu 6:20, Albert 5:15.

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
SA menampilkan seluruh prosedur 5G tanpa jangkar 4G. NSA butuh eNB dan EPC 4G tambahan, jadi lebih mahal dan lebih rumit. Skor matriks: SA 380 dan NSA 290.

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
- Kurs kartu SIM diasumsikan EUR 1 = Rp19.500.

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
Jalur cadangannya modem 5G SIM8262E-M2 atau UERANSIM. Core network dan user plane bisa diuji dengan UERANSIM tanpa menunggu radio dan kartu SIM.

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
Selamat pagi/siang Bapak/Ibu. Kami dari tim Capstone, saya Dipa bersama Wahyu dan Albert. Kami mengusulkan jaringan seluler 5G privat di kampus, dibangun dari perangkat lunak open-source, sebagai sarana praktik mahasiswa.

**Slide 2, Tim (Dipa)**
Kami bertiga: Albert, Wahyu, dan saya Dipa, dibimbing oleh tiga dosen pembimbing.

**Slide 3, Pokok bahasan (Dipa)**
Presentasi kami terdiri dari tiga bab. Bab pertama akan disampaikan Wahyu.

**Slide 4, Pembatas BAB I (Wahyu)**
Langsung lanjut ke latar belakang.

**Slide 5, Latar belakang: kuesioner (Wahyu)**
Di prodi, 5G baru dibahas di satu mata kuliah teori, Sistem Komunikasi Bergerak, ditambah kuliah tamu. Dari 15 mahasiswa yang kami tanya, 86,7 persen menilai pembelajaran jaringan didominasi teori dan simulasi, 80 persen kurang percaya diri menangani perangkat langsung, dan 80 persen menilai testbed 5G mendesak. Catatan: 15 responden ini data awal, bukan generalisasi.

**Slide 6, Latar belakang: Wi-Fi (Wahyu)**
Ini hasil ukur kami di Taman Internet Elektro. Latensinya biasanya rendah, tetapi pernah melonjak sampai 611 milidetik, dan uji TCP berhenti sebelum selesai. Ini kondisi saat itu saja, penyebabnya belum kami ketahui. Yang lebih penting, Wi-Fi tidak punya kartu SIM dan core network, jadi tidak bisa dipakai belajar seluler.

**Slide 7, Latar belakang: open-source (Wahyu)**
Sekarang jaringan 5G lengkap bisa dibangun dengan perangkat lunak open-source. SDR adalah radio yang bisa diprogram, software base station mengatur radio, dan core network menjadi pusat kendali jaringan. Popa dkk. (2026) sudah membuktikan rangkaian ini berjalan. Yang belum ada adalah sistem fisiknya di prodi kita.

**Slide 8, Solusi (Wahyu)**
Solusi kami jaringan 5G Standalone privat. Radionya di Kampus Bukit, core network-nya di data center CVU Sudirman, keduanya terhubung lewat jaringan kampus. Mahasiswa bisa melihat dan mengoperasikan langsung.

**Slide 9, Rumusan masalah dan tujuan (Wahyu)**
Ada tiga rumusan masalah: cara merancang dan membangun, cara mengintegrasikan, dan bagaimana unjuk kerjanya. Setiap rumusan dijawab oleh satu tujuan di sebelah kanan.

**Slide 10, Manfaat (Wahyu)**
Manfaatnya untuk mahasiswa, program studi, pengelola TIK kampus, dan kampus lain yang ingin membangun sistem serupa.

**Slide 11, Batasan (Wahyu)**
Kami fokus pada prototype skala laboratorium: jaringan 5G Standalone di dalam ruangan dengan daya rendah. Kami tidak mengerjakan edge computing, network slicing, beamforming, handover, dan modul praktikum.

**Slide 12, Pola Capstone (Wahyu)**
Tiga bagian kerja tadi digabung menjadi satu prototype jaringan 5G, lengkap dengan dokumentasi supaya bisa dibangun ulang.

**Slide 13, Pembatas BAB II (Wahyu)**
Langsung lanjut ke tinjauan mutakhir.

**Slide 14, Tinjauan mutakhir (Wahyu)**
Kami meninjau enam penelitian. Jaringan 5G open-source terbukti layak, tetapi ada yang memakai radio komersial, ada yang hanya simulasi, dan ada yang masih memakai core 4G. Baris terakhir adalah rencana kami.

**Slide 15, Posisi Capstone (Wahyu)**
Ada tiga celah yang kami isi: perangkat yang terjangkau, perbandingan langsung dengan Wi-Fi kampus, dan dokumentasi untuk pembelajaran. Selanjutnya landasan teori oleh Dipa.

**Slide 16, Arsitektur 5G (Dipa)**
Ada dua jenis 5G. NSA masih menumpang core 4G. SA memakai core 5G sendiri, jadi seluruh prosesnya bisa dipelajari.

**Slide 17, Fungsi core network (Dipa)**
Core network adalah pusat kendali jaringan seluler: menentukan siapa yang boleh terhubung, membuat sesi data, dan meneruskan data ke internet. Di 5G tugasnya dibagi ke beberapa fungsi. Yang utama ada tiga: AMF untuk registrasi, SMF untuk membuat sesi data, dan UPF untuk meneruskan data. Sisanya mendukung otentikasi, data pelanggan, dan direktori fungsi.

**Slide 18, Base station (gNB) (Albert)**
Base station menghubungkan smartphone ke core network dan mengatur jadwal pengiriman data. Contohnya, dengan jarak subcarrier 30 kHz, kanal 20 MHz berisi 51 resource block. Downlink dan uplink bergantian di kanal yang sama, dengan porsi downlink lebih besar.

**Slide 19, SDR (Albert)**
SDR adalah radio yang fungsinya diatur lewat software. Perangkat kerasnya hanya mengubah sinyal radio menjadi data digital, lalu seluruh pengolahan 5G dikerjakan software di PC. Karena itu satu perangkat bisa dipakai di banyak pita dan biayanya terjangkau untuk riset.

**Slide 20, Spektrum (Albert)**
Spektrum 5G dibagi tiga. Low-band di bawah 1 GHz jangkauannya paling luas tetapi kapasitasnya kecil. High-band atau mmWave di atas 24 GHz kapasitasnya sangat besar tetapi jangkauannya pendek. Mid-band di antaranya menyeimbangkan keduanya. Low-band dan mid-band disebut FR1, high-band disebut FR2. Pita yang kami pilih dibahas di BAB III.

**Slide 21, Virtualisasi (Dipa)**
Virtualisasi membagi satu server fisik menjadi beberapa mesin virtual. Core network dan server ukur bisa dijalankan di VM, sehingga hemat perangkat keras dan mudah dicadangkan. Radio tidak bisa di VM karena SDR harus tersambung langsung ke PC lewat USB.

**Slide 22, Registrasi dan sesi data (Dipa)**
Ada tiga tahap sampai smartphone terhubung. Pertama registrasi: smartphone minta masuk. Kedua otentikasi: core network mengecek kartu SIM, dan kartu SIM juga mengecek jaringannya. Ketiga PDU session: jalur data dibuka, barulah internet jalan. Proses inilah yang tidak ada di Wi-Fi.

**Slide 23, Evaluasi kinerja (Albert)**
Throughput 5G dipengaruhi lebar pita, modulasi, dan jumlah layer. Secara teori, kanal 20 MHz dengan satu antena mencapai 57,3 Mbps pada 64-QAM dan 76,4 Mbps pada 256-QAM. Hasil ukur nyata dengan SDR sejenis lebih rendah, sekitar 28 Mbps (Stoian dkk., 2026).

**Slide 24, Pembatas BAB III (Dipa)**
Langsung lanjut ke alur pengerjaan.

**Slide 25, Alur pengerjaan (Dipa)**
Ada enam fase berurutan. Di fase implementasi, kami mulai dari core network, lalu user plane, baru radio. Dengan begitu, kalau ada gangguan, sumbernya mudah dicari. Bila desain belum disetujui atau integrasi gagal, kami perbaiki lalu ulangi.

**Slide 26, Lokasi (Dipa)**
Dua lokasi: radio di Lab Kampus Bukit, core network di data center CVU Kampus Sudirman. PC di Bukit memakai kabel LAN supaya hasilnya tidak terpengaruh Wi-Fi.

**Slide 27, Pemilihan komponen (Dipa)**
Setiap komponen kami pilih dengan matriks berbobot dari studi literatur dan dokumentasi resmi. Hasilnya: 5G Standalone, Open5GS untuk core network, srsRAN Project untuk base station, LibreSDR B220 Mini untuk radio, dan pita n78. Titik abu-abu adalah alternatif yang nilainya lebih rendah.

**Slide 28, Perangkat radio (Albert)**
SDR yang kami pakai adalah LibreSDR B220 Mini. Rentangnya 70 MHz sampai 6 GHz, jadi mencakup n78. Rancangannya mengacu pada USRP B210 yang sudah banyak dipakai dalam penelitian, dengan harga jauh lebih rendah. Perangkat kami uji dulu sebelum dipakai.

**Slide 29, Arsitektur sistem (Dipa)**
Ini rancangan lengkapnya. Smartphone terhubung lewat radio ke LibreSDR B220 Mini, lalu ke PC base station yang menjalankan srsRAN di Bukit. Core network memakai Open5GS. Sinyal kontrol dikirim ke VM-1, data pengguna dikirim ke VM-2 lalu ke internet. VM-3 untuk mengukur.

**Slide 30, Konfigurasi (Albert)**
Parameter ini harus sama di core network dan base station. Kalau satu saja berbeda, smartphone gagal tersambung. Perangkat ujinya smartphone yang mendukung 5G Standalone di pita n78. Cadangannya modem 5G atau simulator. Tiap VM memakai 2 vCore, 4 GB RAM, dan 30 GB penyimpanan.

**Slide 31, Target unjuk kerja (Albert)**
Ada empat target utama: throughput di atas 30 Mbps, latensi di bawah 35 milidetik, packet loss di bawah 0,1 persen, dan efisiensi spektral minimal 1,5. Angkanya diambil dari teori dan penelitian sejenis. Target throughput 30 Mbps sekitar separuh batas teori, dekat dengan hasil SDR sejenis 28 Mbps. Acuan 0,1 persen dari 3GPP hanya sebagai pembanding kasar.

**Slide 32, Variabel uji (Albert)**
Yang kami ubah, misalnya protokol dan jumlah perangkat. Yang kami amati, misalnya throughput dan latensi. Yang dijaga tetap, misalnya frekuensi dan bandwidth.

**Slide 33, Rencana pengujian (Albert)**
Ada delapan pengujian, dimulai dari yang tanpa radio. Pengujian terakhir membandingkan dengan Wi-Fi di lokasi, perangkat, dan server yang sama. Target V1 dan V7 ditetapkan saat perancangan karena belum ada acuan yang sebanding.

**Slide 34, Risiko (Dipa)**
Kami sudah menyiapkan mitigasi lima risiko utama. Yang paling penting, core network tetap bisa dikerjakan dengan simulator walaupun radio atau kartu SIM terlambat.

**Slide 35, Anggaran (Dipa)**
Total biaya Rp7.792.461. Bagian terbesar untuk SDR, lalu kartu SIM yang bisa diprogram. VM, PC lab, smartphone, dan perangkat lunak memakai aset kampus. Sumber dananya Hibah Penelitian Fundamental Unud.

**Slide 36, Jadwal (Dipa)**
Pengerjaan direncanakan 27 minggu dalam dua semester. Warna biru tua adalah tahap implementasi.

**Slide 37, Penutup (Dipa)**
Sekian presentasi kami. Kami mohon masukan dan arahan Bapak/Ibu. Pembagian menjawab: Dipa untuk core network, Wahyu untuk latar belakang dan user plane, Albert untuk radio dan pengujian.
