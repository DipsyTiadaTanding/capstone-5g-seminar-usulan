# -*- coding: utf-8 -*-
# (pembicara, judul singkat, detik, catatan)
C = [
('Dipa','Sampul',30,'Selamat pagi/siang Bapak/Ibu. Kami dari tim Capstone, saya Dipa bersama Wahyu dan Albert. Kami mengusulkan jaringan seluler 5G privat di kampus, dibangun dari perangkat lunak open-source, sebagai sarana praktik mahasiswa.'),
('Dipa','Tim',15,'Kami bertiga: Albert, Wahyu, dan saya Dipa, dibimbing oleh tiga dosen pembimbing.'),
('Dipa','Pokok bahasan',10,'Presentasi kami terdiri dari tiga bab. Bab pertama akan disampaikan Wahyu.'),
('Wahyu','Pembatas BAB I',5,'Langsung lanjut ke latar belakang.'),
('Wahyu','Latar belakang: kuesioner',50,'Di prodi, 5G baru dibahas di satu mata kuliah teori, Sistem Komunikasi Bergerak, ditambah kuliah tamu. Dari 15 mahasiswa yang kami tanya, 86,7 persen menilai pembelajaran jaringan didominasi teori dan simulasi, 80 persen kurang percaya diri menangani perangkat langsung, dan 80 persen menilai testbed 5G mendesak. Catatan: 15 responden ini data awal, bukan generalisasi.'),
('Wahyu','Latar belakang: Wi-Fi',45,'Ini hasil ukur kami di Taman Internet Elektro. Latensinya biasanya rendah, tetapi pernah melonjak sampai 611 milidetik, dan uji TCP berhenti sebelum selesai. Ini kondisi saat itu saja, penyebabnya belum kami ketahui. Yang lebih penting, Wi-Fi tidak punya kartu SIM dan core network, jadi tidak bisa dipakai belajar seluler.'),
('Wahyu','Latar belakang: open-source',40,'Sekarang jaringan 5G lengkap bisa dibangun dengan perangkat lunak open-source. SDR adalah radio yang bisa diprogram, software base station mengatur radio, dan core network menjadi pusat kendali jaringan. Popa dkk. (2026) sudah membuktikan rangkaian ini berjalan. Yang belum ada adalah sistem fisiknya di prodi kita.'),
('Wahyu','Solusi',35,'Solusi kami jaringan 5G Standalone privat. Radionya di Kampus Bukit, core network-nya di data center CVU Sudirman, keduanya terhubung lewat jaringan kampus. Mahasiswa bisa melihat dan mengoperasikan langsung.'),
('Wahyu','Rumusan masalah dan tujuan',40,'Ada tiga rumusan masalah: cara merancang dan membangun, cara mengintegrasikan, dan bagaimana unjuk kerjanya. Setiap rumusan dijawab oleh satu tujuan di sebelah kanan.'),
('Wahyu','Manfaat',20,'Manfaatnya untuk mahasiswa, program studi, pengelola TIK kampus, dan kampus lain yang ingin membangun sistem serupa.'),
('Wahyu','Batasan',30,'Kami fokus pada prototype skala laboratorium: jaringan 5G Standalone di dalam ruangan dengan daya rendah. Kami tidak mengerjakan edge computing, network slicing, beamforming, handover, dan modul praktikum.'),
('Wahyu','Pola Capstone',30,'Tiga bagian kerja tadi digabung menjadi satu prototype jaringan 5G, lengkap dengan dokumentasi supaya bisa dibangun ulang.'),
('Wahyu','Pembatas BAB II',5,'Langsung lanjut ke tinjauan mutakhir.'),
('Wahyu','Tinjauan mutakhir',45,'Kami meninjau enam penelitian. Jaringan 5G open-source terbukti layak, tetapi ada yang memakai radio komersial, ada yang hanya simulasi, dan ada yang masih memakai core 4G. Baris terakhir adalah rencana kami.'),
('Wahyu','Posisi Capstone',35,'Ada tiga celah yang kami isi: perangkat yang terjangkau, perbandingan langsung dengan Wi-Fi kampus, dan dokumentasi untuk pembelajaran. Selanjutnya landasan teori oleh Dipa.'),
('Dipa','Arsitektur 5G',45,'Ada dua jenis 5G. NSA masih menumpang core 4G. SA memakai core 5G sendiri, jadi seluruh prosesnya bisa dipelajari.'),
('Dipa','Fungsi core network',35,'Core network adalah pusat kendali jaringan seluler: menentukan siapa yang boleh terhubung, membuat sesi data, dan meneruskan data ke internet. Di 5G tugasnya dibagi ke beberapa fungsi. Yang utama ada tiga: AMF untuk registrasi, SMF untuk membuat sesi data, dan UPF untuk meneruskan data. Sisanya mendukung otentikasi, data pelanggan, dan direktori fungsi.'),
('Albert','Base station (gNB)',35,'Base station menghubungkan smartphone ke core network dan mengatur jadwal pengiriman data. Contohnya, dengan jarak subcarrier 30 kHz, kanal 20 MHz berisi 51 resource block. Downlink dan uplink bergantian di kanal yang sama, dengan porsi downlink lebih besar.'),
('Albert','SDR',40,'SDR adalah radio yang fungsinya diatur lewat software. Perangkat kerasnya hanya mengubah sinyal radio menjadi data digital, lalu seluruh pengolahan 5G dikerjakan software di PC. Karena itu satu perangkat bisa dipakai di banyak pita dan biayanya terjangkau untuk riset.'),
('Albert','Spektrum',35,'Spektrum 5G dibagi tiga. Low-band di bawah 1 GHz jangkauannya paling luas tetapi kapasitasnya kecil. High-band atau mmWave di atas 24 GHz kapasitasnya sangat besar tetapi jangkauannya pendek. Mid-band di antaranya menyeimbangkan keduanya. Low-band dan mid-band disebut FR1, high-band disebut FR2. Pita yang kami pilih dibahas di BAB III.'),
('Dipa','Virtualisasi',25,'Virtualisasi membagi satu server fisik menjadi beberapa mesin virtual. Core network dan server ukur bisa dijalankan di VM, sehingga hemat perangkat keras dan mudah dicadangkan. Radio tidak bisa di VM karena SDR harus tersambung langsung ke PC lewat USB.'),
('Dipa','Registrasi dan sesi data',45,'Ada tiga tahap sampai smartphone terhubung. Pertama registrasi: smartphone minta masuk. Kedua otentikasi: core network mengecek kartu SIM, dan kartu SIM juga mengecek jaringannya. Ketiga PDU session: jalur data dibuka, barulah internet jalan. Proses inilah yang tidak ada di Wi-Fi.'),
('Albert','Evaluasi kinerja',40,'Throughput 5G dipengaruhi lebar pita, modulasi, dan jumlah layer. Secara teori, kanal 20 MHz dengan satu antena mencapai 57,3 Mbps pada 64-QAM dan 76,4 Mbps pada 256-QAM. Hasil ukur nyata dengan SDR sejenis lebih rendah, sekitar 28 Mbps (Stoian dkk., 2026).'),
('Dipa','Pembatas BAB III',5,'Langsung lanjut ke alur pengerjaan.'),
('Dipa','Alur pengerjaan',35,'Ada enam fase berurutan. Di fase implementasi, kami mulai dari core network, lalu user plane, baru radio. Dengan begitu, kalau ada gangguan, sumbernya mudah dicari. Bila desain belum disetujui atau integrasi gagal, kami perbaiki lalu ulangi.'),
('Dipa','Lokasi',25,'Dua lokasi: radio di Lab Kampus Bukit, core network di data center CVU Kampus Sudirman. PC di Bukit memakai kabel LAN supaya hasilnya tidak terpengaruh Wi-Fi.'),
('Dipa','Pemilihan komponen',40,'Setiap komponen kami pilih dengan matriks berbobot dari studi literatur dan dokumentasi resmi. Hasilnya: 5G Standalone, Open5GS untuk core network, srsRAN Project untuk base station, LibreSDR B220 Mini untuk radio, dan pita n78. Titik abu-abu adalah alternatif yang nilainya lebih rendah.'),
('Albert','Perangkat radio',30,'SDR yang kami pakai adalah LibreSDR B220 Mini. Rentangnya 70 MHz sampai 6 GHz, jadi mencakup n78. Rancangannya mengacu pada USRP B210 yang sudah banyak dipakai dalam penelitian, dengan harga jauh lebih rendah. Perangkat kami uji dulu sebelum dipakai.'),
('Dipa','Arsitektur sistem',50,'Ini rancangan lengkapnya. Smartphone terhubung lewat radio ke LibreSDR B220 Mini, lalu ke PC base station yang menjalankan srsRAN di Bukit. Core network memakai Open5GS. Sinyal kontrol dikirim ke VM-1, data pengguna dikirim ke VM-2 lalu ke internet. VM-3 untuk mengukur.'),
('Albert','Konfigurasi',30,'Parameter ini harus sama di core network dan base station. Kalau satu saja berbeda, smartphone gagal tersambung. Perangkat ujinya smartphone yang mendukung 5G Standalone di pita n78. Cadangannya modem 5G atau simulator. Tiap VM memakai 2 vCore, 4 GB RAM, dan 30 GB penyimpanan.'),
('Albert','Target unjuk kerja',40,'Ada empat target utama: throughput di atas 30 Mbps, latensi di bawah 35 milidetik, packet loss di bawah 0,1 persen, dan efisiensi spektral minimal 1,5. Angkanya diambil dari teori dan penelitian sejenis. Target throughput 30 Mbps sekitar separuh batas teori, dekat dengan hasil SDR sejenis 28 Mbps. Acuan 0,1 persen dari 3GPP hanya sebagai pembanding kasar.'),
('Albert','Variabel uji',20,'Yang kami ubah, misalnya protokol dan jumlah perangkat. Yang kami amati, misalnya throughput dan latensi. Yang dijaga tetap, misalnya frekuensi dan bandwidth.'),
('Albert','Rencana pengujian',45,'Ada delapan pengujian, dimulai dari yang tanpa radio. Pengujian terakhir membandingkan dengan Wi-Fi di lokasi, perangkat, dan server yang sama. Target V1 dan V7 ditetapkan saat perancangan karena belum ada acuan yang sebanding.'),
('Dipa','Risiko',35,'Kami sudah menyiapkan mitigasi lima risiko utama. Yang paling penting, core network tetap bisa dikerjakan dengan simulator walaupun radio atau kartu SIM terlambat.'),
('Dipa','Anggaran',25,'Total biaya Rp7.792.461. Bagian terbesar untuk SDR, lalu kartu SIM yang bisa diprogram. VM, PC lab, smartphone, dan perangkat lunak memakai aset kampus. Sumber dananya Hibah Penelitian Fundamental Unud.'),
('Dipa','Jadwal',20,'Pengerjaan direncanakan 27 minggu dalam dua semester. Warna biru tua adalah tahap implementasi.'),
('Dipa','Penutup',15,'Sekian presentasi kami. Kami mohon masukan dan arahan Bapak/Ibu. Pembagian menjawab: Dipa untuk core network, Wahyu untuk latar belakang dan user plane, Albert untuk radio dan pengujian.'),
]
assert len(C) == 37
if __name__ == '__main__':
    from collections import Counter
    d = Counter()
    for p, _, t, _ in C: d[p] += t
    print({k: f'{v//60}:{v%60:02d}' for k, v in d.items()}, sum(d.values()) / 60)
