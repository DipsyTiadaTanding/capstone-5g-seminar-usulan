# -*- coding: utf-8 -*-
from lib import *
D=[]
def new(*a,**k): s=S(*a,**k); D.append(s); return s
def rings(s,cx,cy,rs,op=.35,c=WHITE):
    for r in rs: s.c(cx,cy,r,'none',c,2,op)
def bab(k,judul,isi,notes):
    s=new('section',bg=BLUE)
    with s.g('motif',760,60,520,600):
        rings(s,1150,360,[70,150,230,310,390]); s.ic('cell-tower',1090,300,120,WHITE)
    with s.g('judul',64,180,680,420):
        s.t(64,200,k,26,c=GOLD,b=True)
        y=s.t(64,246,judul,68,w=680,c=WHITE,b=True,lh=1.1)
        s.r(64,y+22,96,5,GOLD)
        s.t(64,y+54,isi,24,w=640,c=WHITE,lh=1.5)
    s.t(1216,682,str(s.no),13,c=WHITE,a='end')
    s.notes=notes; return s

# 1 sampul
s=new('cover')
s.add(f'<rect id="bidang" data-pptx-role="decoration" x="860" y="0" width="420" height="720" fill="{BLUE}"/>')
with s.g('motif',861,60,418,600):
    rings(s,1070,360,[90,150,205]); s.ic('cell-tower',1000,290,140,WHITE)
with s.g('kop',64,44,780,96):
    s.im('foto_logo_unud.png',64,54,77,76); s.im('foto_logo_teknik.png',161,54,56,76); s.im('foto_logo_elektro.png',229,54,130,76)
    s.t(387,68,'Program Studi Teknik Elektro',20,b=True); s.t(387,98,'Fakultas Teknik, Universitas Udayana',18,c=GREY)
with s.g('judul',64,176,780,300):
    s.t(64,180,'Seminar Usulan Capstone Project',22,c=BLUE,b=True)
    s.t(64,222,'Rancang Bangun Sistem Layanan __Mobile Broadband__ Kampus sebagai Wahana Pemahaman Praktis Teknologi Seluler di'+chr(10)+'Program Studi Teknik Elektro'+chr(10)+'Universitas Udayana',35,w=780,b=True,lh=1.24)
with s.g('tim',64,520,370,150):
    s.l(64,522,424,522,INK,2); s.t(64,534,'Tim',16,c=BLUE,b=True)
    s.t(64,562,'Albertus Riko Jannesta\nPutu Wahyu Ari Wiratama\nI Made Danadipa Ekawan Putra',18,lh=1.55)
with s.g('pembimbing',450,520,394,150):
    s.l(450,522,820,522,INK,2); s.t(450,534,'Pembimbing',16,c=BLUE,b=True)
    s.t(450,562,'Dr. Nyoman Putra Sastra, ST., MT.\nDr. Dewa Made Wiharta, S.T., M.T.\nI Gusti Ayu Garnita Darmaputri, S.T., M.T.',18,lh=1.55)
s.notes='[Dipa] Salam pembuka, perkenalkan tim dan pembimbing. Sebutkan judul, lalu: "kami membangun jaringan seluler 5G Standalone privat berbasis perangkat lunak open-source sebagai sarana praktik mahasiswa." ±30 detik.'

# 2 tim
s=new().head('TIM','Profil tim Capstone Project')
org=[('albert','Albertus Riko Jannesta','2305541011','Dr. Dewa Made Wiharta, S.T., M.T.','I Gusti Ayu Garnita Darmaputri, S.T., M.T.'),
('wahyu','Putu Wahyu Ari Wiratama','2305541005','Dr. Nyoman Putra Sastra, ST., MT.','Dr. Dewa Made Wiharta, S.T., M.T.'),
('dipa','I Made Danadipa Ekawan Putra','2305541052','I Gusti Ayu Garnita Darmaputri, S.T., M.T.','Dr. Nyoman Putra Sastra, ST., MT.')]
for i,(f_,nm,nim,p1,p2) in enumerate(org):
    x=64+i*400
    with s.g(f'profil{i}',x,140,352,525):
        s.im(f'foto_{f_}.png',x+56,140,240,300)
        s.t(x+176,452,nm,22,b=True,a='middle'); s.t(x+176,484,nim,19,c=GREY,a='middle')
        s.l(x,526,x+352,526,BLUE,3)
        s.t(x,538,'Pembimbing 1',14,c=BLUE,b=True); s.t(x,557,p1,17)
        s.t(x,596,'Pembimbing 2',14,c=BLUE,b=True); s.t(x,615,p2,17)

# 3 agenda
s=new('toc').head('POKOK BAHASAN','Presentasi ini terbagi menjadi tiga bab'); s.notes='[Dipa] Sebutkan tiga bab secara singkat, lalu serahkan ke Wahyu untuk BAB I.'
with s.g('daftar',64,170,1152,480):
    for i,(n,j,t) in enumerate([('I','Pendahuluan','Latar belakang, rumusan masalah, tujuan, manfaat, dan batasan'),('II','Tinjauan Pustaka','Penelitian terdahulu dan landasan teori jaringan 5G'),('III','Metode Pengerjaan','Alur, pemilihan komponen, rancangan sistem, pengujian, dan jadwal')]):
        y=180+i*156
        s.l(64,y,1216,y,INK if i==0 else LINE,2); s.t(64,y+32,'BAB '+n,38,c=BLUE,b=True)
        s.t(270,y+34,j,34,b=True); s.t(270,y+84,t,22,c=GREY)

bab('BAB I','Pendahuluan','Mengapa kampus perlu jaringan 5G sendiri','[Wahyu] Masuk ke latar belakang.')

# 5 LB1
s=new().head('BAB I · LATAR BELAKANG','Pembelajaran 5G di prodi masih didominasi teori dan simulasi')
with s.g('kuesioner',64,170,1152,410):
    for i,(p,n,t) in enumerate([('86,7%',13,'menilai pembelajaran jaringan didominasi teori dan simulasi'),('80%',12,'kurang percaya diri mengonfigurasi perangkat jaringan langsung'),('80%',12,'menilai testbed 5G mandiri mendesak hingga sangat mendesak')]):
        y=184+i*132
        s.t(64,y,p,72,c=BLUE,b=True,lh=1)
        s.t(330,y+10,t,23,w=420,lh=1.35)
        for k in range(15):
            s.c(800+k*27.5,y+28,9,BLUE if k<n else LINE); s.r(791.5+k*27.5,y+41,17,26,BLUE if k<n else LINE,8)
        if i<2: s.l(64,y+112,1216,y+112)
    s.t(1216,548,'1 ikon = 1 responden',15,c=GREY,a='end')
with s.g('simpul',64,590,1152,76):
    s.t(64,592,'Akses ke jaringan 5G operator juga sulit, sehingga muncul {{skill gap}} antara lulusan dan kebutuhan industri.',21,w=1150)
    s.t(64,636,'Kuesioner awal, 15 mahasiswa Teknik Elektro konsentrasi Telekomunikasi Multimedia angkatan 2023–2024, 10 Oktober 2026. Konteks: Kizilkaya et al. (2021).',15,c=GREY)
s.notes='[Wahyu] Masalah utama: belum ada sistem 5G fisik untuk praktik registrasi, otentikasi, PDU session, dan pengukuran. Bacakan tiga angka kuesioner. 5G hanya dibahas di satu mata kuliah teoretis (Sistem Komunikasi Bergerak, 3 SKS) dan kuliah tamu.'

# 7 LB3
s=new().head('BAB I · LATAR BELAKANG','Wi-Fi kampus belum konsisten saat kami ukur')
with s.g('ping',64,180,660,250):
    s.t(64,184,'Latensi ping (ms)',20,b=True)
    for i,(n,v) in enumerate([('Median',6),('Rata-rata',49),('Maksimum',611)]):
        y=224+i*64; w=round(max(5,v*.68)); s.t(64,y+6,n,20,c=GREY); s.r(190,y,w,42,BLUE if v==611 else '#A9B8EC'); s.t(190+w+12,y+2,str(v),26,b=True)
with s.g('angka',64,440,660,180):
    for i,(a_,b_) in enumerate([('−81 dBm','sinyal Wi-Fi 5 GHz yang tersambung, tergolong lemah'),('9,33 Mbps','hasil uji UDP, packet loss 0,036%')]):
        x=64+i*330; s.l(x,444,x+300,444,INK,2); s.t(x,456,a_,31,b=True,c=BLUE); s.t(x,504,b_,18,w=300,c=GREY)
with s.g('bukti',750,176,470,470):
    s.im('rssi.png',750,180,196,425)
    for i,(a_,b_,c_) in enumerate([('Padat','25 access point berebut pita 2,4 GHz',INK),('Terputus','Uji kirim data (TCP) berhenti sebelum selesai',INK),('Bukan seluler','Wi-Fi tidak punya SIM, registrasi, dan core network untuk dipelajari',BLUE)]):
        y=180+i*130; s.l(972,y,1216,y,c_,2); s.t(972,y+10,a_,22,b=True,c=c_); s.t(972,y+44,b_,18,w=240,c=GREY)
with s.g('sumber',64,630,680,30): s.t(64,634,'Taman Internet Elektro, 21 Oktober 2026 ±13.38 WITA. Tangkapan layar: pita 5 GHz',15,c=GREY)
s.notes='[Wahyu] Ini pengukuran kami sendiri, bukan klaim umum: latensi umumnya rendah tetapi ada lonjakan 611 ms dan TCP terhenti. Yang lebih penting: Wi-Fi tidak punya SIM, AMF, UPF, N2, N3.'

# 6 LB2
s=new().head('BAB I · LATAR BELAKANG','Jaringan 5G utuh kini bisa dibangun dengan perangkat lunak open-source')
with s.g('rantai',64,190,1152,240):
    it=[('device-mobile','Smartphone 5G','perangkat UE'),('broadcast','SDR','radio yang bisa diprogram'),('cell-tower','Base station','gNB berbasis software'),('hard-drives','Core network','pusat kendali jaringan'),('globe','Internet','jaringan tujuan')]
    for i,(ik,a_,b_) in enumerate(it):
        cx=164+i*238
        s.c(cx,260,62,BLUE if i in(1,2,3) else PALE); s.ic(ik,cx-34,226,68,WHITE if i in(1,2,3) else BLUE)
        if i<4: s.l(cx+74,260,cx+160,260,BLUE,3,both=True)
        s.t(cx,340,a_,24,b=True,a='middle'); s.t(cx,374,b_,17,c=GREY,a='middle')
with s.g('bukti',64,460,560,190):
    s.l(64,462,600,462,BLUE,4); s.t(64,476,'Sudah terbukti',22,b=True,c=BLUE)
    s.t(64,514,'Campus5G menjalankan base station dan core network open-source pada skala kampus (Ferguson et al., 2025). Versi dengan SDR juga berhasil (Popa et al., 2026; Stoian et al., 2026).',20,w=530)
with s.g('celah',680,460,536,190):
    s.l(680,462,1216,462,GOLD,4); s.t(680,476,'Belum ada di prodi',22,b=True)
    s.t(680,514,'Sistem 5G fisik untuk praktik registrasi, sesi data, dan pengukuran pada perangkat nyata.',20,w=520)
s.notes='[Wahyu] Open5GS + srsRAN + SDR terbukti membentuk 5G SA end-to-end (Popa et al., 2026), jadi solusinya terjangkau bagi kampus.'

# 8 solusi
s=new().head('BAB I · SOLUSI','Kami mengusulkan jaringan 5G Standalone privat yang dioperasikan mahasiswa')
with s.g('diagram',64,190,1152,270):
    s.r(64,200,480,250,PALE); s.t(88,214,'Kampus Bukit Jimbaran',20,b=True,c=BLUE)
    s.r(736,200,480,250,PALE); s.t(760,214,'Data center CVU, Kampus Sudirman',20,b=True,c=BLUE)
    for x,ik,a_ in [(150,'device-mobile','Smartphone'),(304,'broadcast','SDR'),(458,'desktop-tower','PC gNB'),(850,'hard-drives','Control plane'),(1070,'arrows-left-right','User plane')]:
        s.c(x,320,50,BLUE); s.ic(ik,x-28,292,56,WHITE); s.t(x,384,a_,20,b=True,a='middle')
    s.l(206,320,248,320,BLUE,3); s.l(360,320,402,320,BLUE,3); s.l(512,320,794,320,BLUE,3,both=True); s.l(906,320,1014,320,BLUE,3)
    s.t(640,276,'jaringan kampus',18,c=GREY,a='middle')
with s.g('nilai',64,490,1152,160):
    for i,(a_,b_) in enumerate([('Nyata','Smartphone 5G akan tersambung dengan kartu SIM yang kami program sendiri'),('Terbuka','Setiap prosedur, log, dan parameter bisa dilihat dan diubah'),('Terjangkau','Memakai server kampus, perangkat lunak open-source, dan SDR berharga terjangkau')]):
        x=64+i*400; s.l(x,494,x+352,494,INK,2); s.t(x,508,a_,26,b=True); s.t(x,550,b_,20,w=345,c=GREY)
s.notes='[Wahyu] Solusi: sistem layanan mobile broadband kampus yang dapat dioperasikan dan dipelajari langsung oleh mahasiswa.'

# 9 rumusan & tujuan
s=new().head('BAB I · RUMUSAN MASALAH DAN TUJUAN','Tiga rumusan masalah dijawab oleh tiga tujuan')
R=[('Bagaimana rancang bangun dan implementasi sistem layanan mobile broadband kampus di Prodi Teknik Elektro sebagai wahana pemahaman praktis teknologi seluler bagi mahasiswa?','**Merancang dan membangun** jaringan privat berbasis perangkat lunak core network dan RAN sebagai sistem layanan mobile broadband kampus di Prodi Teknik Elektro.'),
('Bagaimana mengintegrasikan core network, base station, SDR, dan UE sehingga layanan end-to-end dapat berjalan?','**Mengintegrasikan** seluruh komponen sehingga pengguna dapat registrasi, membentuk sesi data, dan mengakses jaringan eksternal.'),
('Bagaimana unjuk kerja jaringan (throughput, latensi, packet loss, efisiensi spektral) dibandingkan Wi-Fi kampus dan nilai teoretis 5G?','**Mengukur dan memvalidasi** throughput, efisiensi spektral, latensi, dan packet loss terhadap target, Wi-Fi kampus, dan nilai teoretis 5G.')]
with s.g('pasangan',64,150,1152,510):
    s.r(692,206,524,446,PALE)
    s.t(140,170,'Rumusan masalah',18,b=True,c=GREY); s.t(716,170,'Tujuan',18,b=True,c=BLUE)
    for i,(a_,b_) in enumerate(R):
        y=206+i*150; s.l(64,y,1216,y,INK if i==0 else LINE,2 if i==0 else 1.5)
        s.t(64,y+20,str(i+1),56,c=BLUE,b=True,lh=1); s.t(140,y+20,a_,20,w=480); s.l(636,y+72,680,y+72,BLUE,3,arr=True); s.t(716,y+20,b_,20,w=480)
s.notes='[Wahyu] Tiga rumusan: rancang bangun, integrasi, unjuk kerja. Tiap tujuan menjawab satu rumusan masalah.'

# 10 manfaat
s=new().head('BAB I · MANFAAT','Hasilnya bermanfaat bagi empat pihak')
with s.g('manfaat',64,190,1152,440):
    for i,(ik,a_,b_) in enumerate([('student','Mahasiswa','Sistem nyata untuk dipelajari langsung, tidak terbatas teori dan simulasi'),('graduation-cap','Program studi','Sistem yang bisa dikembangkan dan menjadi dasar modul praktikum berikutnya'),('hard-drives','Pengelola TIK','Dokumentasi arsitektur dan konfigurasi sebagai acuan jaringan privat'),('buildings','Kampus lain','Panduan dan catatan kendala bisa dipakai kampus lain untuk membangun sistem serupa')]):
        x=64+i*294; s.l(x,200,x+262,200,BLUE,4); s.ic(ik,x-6,232,96); s.t(x,356,a_,28,b=True); s.t(x,404,b_,24,w=262,c=GREY,lh=1.45)
s.notes='[Wahyu] Manfaat bagi empat pihak.'

# 11 batasan
s=new().head('BAB I · BATASAN','Fokus kami prototype 5G SA skala laboratorium')
with s.g('ya',64,180,560,340):
    s.l(64,184,600,184,BLUE,4); s.t(64,200,'Dikerjakan',28,b=True,c=BLUE)
    s.t(64,252,'Jaringan 5G SA privat\nSmartphone 5G, cadangan modem dan simulator\nUji dalam ruangan, daya pancar rendah\nSeluruh perangkat lunak open-source\nDua semester akademik',23,lh=2.12)
with s.g('tidak',680,180,536,340):
    s.l(680,184,1216,184,GREY,4); s.t(680,200,'Tidak dikerjakan',28,b=True,c=GREY)
    s.t(680,252,'Edge computing (MEC) dan network slicing\nBeamforming dan MIMO precoding\nHandover antarlokasi\nModul praktikum dan buku panduan operasional',23,lh=2.12,c=GREY)
with s.g('luaran',64,550,1152,100):
    s.r(64,550,1152,96,PALE); s.t(92,563,'Luaran',16,b=True,c=BLUE); s.t(92,590,'Prototype jaringan serta dokumentasi arsitektur, konfigurasi, dan deployment',24,b=True)
s.notes='[Wahyu] Luaran berupa prototype plus dokumentasi. UERANSIM dan modem 5G menjadi cadangan. Izin pita 3,5 GHz dikonfirmasi bersama pembimbing sebelum memancar. Lalu serahkan ke Dipa.'

# 12 pola
s=new().head('BAB I · POLA CAPSTONE: PENGEMBANGAN PERANGKAT LUNAK DAN SISTEM TERTANAM','Tiga bagian kerja digabung menjadi satu prototype')
K=[('Core network','Dipa','VM-1, core network, database pelanggan','Registrasi, otentikasi kartu SIM, dan pembentukan sesi data'),('User plane','Wahyu','VM-2, fungsi UPF','Meneruskan data pengguna dari base station ke internet'),('Radio dan pengukuran','Albert','PC Linux, SDR, software base station, server ukur VM-3','Base station berbasis software, transmisi radio, uji unjuk kerja')]
with s.g('pola',64,160,1152,500):
    for i,(a_,o,t_,m) in enumerate(K):
        x=64+i*396; s.r(x,170,360,72,BLUE); s.t(x+20,177,a_,22,b=True,c=WHITE); s.t(x+20,207,o,18,c=WHITE)
        s.r(x,242,360,262,PALE); s.t(x+20,256,'Perangkat',16,b=True,c=BLUE); s.t(x+20,280,t_,20,w=322); s.t(x+20,366,'Metode',16,b=True,c=BLUE); s.t(x+20,390,m,20,w=322)
        s.l(x+180,504,x+180,536,BLUE,3)
    s.l(244,536,1036,536,BLUE,3); s.l(640,536,640,564,BLUE,3,arr=True)
    s.r(64,570,1152,82,WHITE,0,BLUE,3); s.t(640,580,'Prototype jaringan 5G SA privat di kampus',26,b=True,a='middle'); s.t(640,617,'lengkap dengan dokumentasi deployment dan repository konfigurasi',18,c=GREY,a='middle')
s.notes='[Dipa] Kategori: Pengembangan Perangkat Lunak dan Sistem Tertanam. Jelaskan pembagian per bagian sistem; pengujian dan laporan dikerjakan bersama.'

bab('BAB II','Tinjauan Pustaka','Apa yang sudah terbukti, dan teori yang kami pakai','[Dipa] Tinjauan mutakhir lalu landasan teori.')

# 14
s=new().head('BAB II · TINJAUAN MUTAKHIR','Penelitian terdahulu belum memenuhi semua kebutuhan kami')
Y='✓'; N='–'
s.tbl('tabel',72,130,[(246,'Penelitian'),(262,'Sistem yang diteliti'),(60,'Mode','middle'),(110,'Radio fisik','middle'),(110,'Smartphone','middle'),(144,'Skala kampus','middle'),(204,'Keterbatasan / Pembeda')],[
['Ferguson et al. (2025)','Core dan RAN open-source, radio komersial','SA',Y,Y,Y,'Radio kelas komersial'],
['Popa et al. (2026)','Core dan RAN open-source, SDR kelas atas','SA',Y,N,N,'SDR kelas atas'],
['Nurakhov & Marlambekov (2025)','Core dan RAN open-source, tanpa radio','SA',N,N,N,'Radio hanya diemulasi'],
['Stoian et al. (2026)','SDR USB vs radio komersial','SA',Y,Y,Y,'Belum ada pembanding Wi-Fi'],
['Pineda et al. (2023)','Core open-source dan simulator di VM','SA',N,N,N,'Murni emulasi'],
['Rafi et al. (2025)','5G operator komersial','NSA',Y,Y,N,'NSA masih memakai core 4G'],
['Capstone ini (rencana)','Core dan RAN open-source, SDR USB','SA',Y,Y,Y,'SDR terjangkau, banding Wi-Fi']],18,66,hi=6)
s.notes='[Dipa] Enam penelitian: semuanya membuktikan 5G open-source layak, tetapi masing-masing punya keterbatasan yang kami isi. Baris terakhir adalah rencana kami.'

# 15
s=new().head('BAB II · POSISI CAPSTONE','Kami mengisi tiga celah yang belum dijawab bersamaan')
with s.g('celah',64,150,1152,510):
    s.r(752,206,464,446,PALE)
    s.t(300,170,'Penelitian terdahulu',18,b=True,c=GREY); s.t(780,170,'Capstone ini',18,b=True,c=BLUE)
    for i,(ik,k,a_,b_) in enumerate([('currency-circle-dollar','Biaya','Radio komersial atau SDR kelas atas yang sulit dijangkau kampus','**SDR USB** yang lebih terjangkau dan mencakup pita 5G'),('wifi-high','Pembanding','Belum membandingkan 5G privat dengan Wi-Fi kampus di lokasi yang sama','Mengukur **5G dan Wi-Fi** di lokasi, perangkat, dan waktu yang sama'),('student','Pembelajaran','Dokumentasi sebagai sarana belajar di Indonesia masih terbatas','Dokumentasi yang bisa **diulang mahasiswa** dari awal')]):
        y=206+i*150; s.l(64,y,1216,y,INK if i==0 else LINE,2 if i==0 else 1.5)
        s.ic(ik,64,y+24,56); s.t(64,y+90,k,22,b=True); s.t(300,y+30,a_,22,w=400,c=GREY); s.t(780,y+30,b_,22,w=415)
s.notes='[Dipa] Tiga celah yang kami isi: perangkat terjangkau, pembanding Wi-Fi di lokasi sama, dokumentasi pembelajaran di Indonesia.'
