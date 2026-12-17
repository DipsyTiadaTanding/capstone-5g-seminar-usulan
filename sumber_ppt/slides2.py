# -*- coding: utf-8 -*-
import math
from slides1 import *
def box(s,x,y,w,h,a_,b_='',f=WHITE,st=BLUE,c=INK,sz=20):
    s.r(x,y,w,h,f,0,st,2)
    if b_: s.t(x+w/2,y+h/2-sz*1.2,a_,sz,b=True,a='middle',c=c); s.t(x+w/2,y+h/2+4,b_,17,a='middle',c=c if c!=INK else GREY)
    else: s.t(x+w/2,y+h/2-sz*.66,a_,sz,b=True,a='middle',c=c)
# 16 SA vs NSA
s=new().head('BAB II · ARSITEKTUR 5G','5G Standalone memperlihatkan seluruh prosedur 5G, NSA tidak')
with s.g('sa',64,180,710,370):
    s.r(64,180,710,370,PALE); s.t(88,192,'Standalone (SA)',24,b=True,c=BLUE)
    for i,n in enumerate(['NRF','AUSF','UDM','UDR']): box(s,88+i*176,246,132,48,n,sz=18)
    s.l(154,318,682,318,BLUE,2)
    for i in range(4): s.l(154+i*176,294,154+i*176,318,BLUE,2)
    s.l(294,318,294,344,BLUE,2); s.l(542,318,542,344,BLUE,2)
    box(s,224,344,140,52,'AMF',f=BLUE,c=WHITE); box(s,472,344,140,52,'SMF',f=BLUE,c=WHITE)
    box(s,88,470,100,56,'UE'); box(s,234,470,120,56,'gNB'); box(s,472,470,140,56,'UPF'); box(s,654,470,96,56,'Internet',sz=17)
    s.l(188,498,234,498,BLUE,2.5); s.l(354,498,472,498,BLUE,2.5); s.l(612,498,654,498,BLUE,2.5); s.l(294,396,294,470,BLUE,2.5); s.l(542,396,542,470,BLUE,2.5)
    s.t(304,420,'N2',17,b=True,c=BLUE); s.t(552,420,'N4',17,b=True,c=BLUE); s.t(412,468,'N3',17,b=True,c=BLUE,a='middle'); s.t(633,468,'N6',17,b=True,c=BLUE,a='middle')
with s.g('nsa',800,180,416,370):
    s.r(801,181,414,368,WHITE,0,LINE,2); s.t(824,192,'Non-Standalone (NSA)',24,b=True,c=GREY)
    box(s,908,256,200,56,'Core 4G (EPC)',st=GREY,sz=18); box(s,824,372,140,56,'eNB 4G',st=GREY,sz=18); box(s,1052,372,140,56,'gNB 5G',st=GREY,sz=18); box(s,938,474,140,52,'UE',st=GREY)
    s.l(950,312,894,372,GREY,2); s.l(1066,312,1122,372,GREY,2,dash='6,3'); s.l(894,428,960,474,GREY,2); s.l(1122,428,1056,474,GREY,2,dash='6,3'); s.l(964,400,1052,400,GREY,2)
with s.g('arti',64,572,1152,90):
    s.t(64,590,'NSA masih menumpang core 4G, sehingga prosedur core 5G tidak tampak. Garis putus-putus: jalur data 5G. Sumber: 3GPP (2026a, 2026j).',17,c=GREY)
s.notes='[Dipa] SA: control plane dan user plane terpisah, interface berbasis layanan (SBA). NSA menumpang EPC 4G sehingga prosedur core 5G tidak tampak.'

# fungsi core (tambahan Albert, Tabel 2.1)
s=new().head('BAB II · CORE NETWORK','Core network adalah pusat kendali jaringan seluler')
with s.g('def',64,136,1152,96):
    s.r(64,136,1152,90,PALE); s.r(64,136,6,90,BLUE)
    s.t(92,150,'Core network menentukan siapa yang boleh terhubung, membuatkan sesi data, lalu meneruskan',22)
    s.t(92,186,'data pengguna ke internet. Di 5G, tugas itu dibagi ke beberapa fungsi berikut.',22)
s.tbl('fungsi',72,250,[(200,'Fungsi'),(936,'Tugas')],[
['AMF','Mengurus registrasi dan otentikasi perangkat'],
['SMF','Membuat sesi data dan memberi alamat IP'],
['UPF','Meneruskan data pengguna ke internet'],
['AUSF','Memeriksa keaslian kartu SIM'],
['UDM / UDR','Menyimpan data pelanggan'],
['NRF','Mencatat semua fungsi supaya bisa saling menemukan']],21,56)
with s.g('src',64,640,600,30): s.t(64,640,'Sumber: diolah dari 3GPP (2026a)',15,c=GREY)

# gNB (tambahan Albert, Subbab 2.2.3)
s=new().head('BAB II · BASE STATION (gNB)','Base station mengatur pemakaian radio setiap smartphone')
s.tbl('gnb',72,140,[(230,'Konsep'),(600,'Penjelasan'),(306,'Contoh nilai')],[
['Tugas gNB','Menghubungkan smartphone ke core network dan mengatur jadwal pengiriman data','Bisa berupa software di PC'],
['Jarak subcarrier','15 kHz × 2 pangkat μ. Makin lebar jaraknya, makin pendek slot waktunya','30 kHz (μ = 1)'],
['Resource block','Satuan pembagian frekuensi, berisi 12 subcarrier','51 RB pada 20 MHz'],
['TDD','Downlink dan uplink bergantian di kanal yang sama','Porsi downlink lebih besar'],
['Modulasi','Makin baik sinyal, makin banyak bit per simbol','64-QAM (6 bit), 256-QAM (8 bit)']],20,86)
with s.g('sumber',64,632,1152,30): s.t(64,634,'Sumber: 3GPP (2026e, 2026f)',15,c=GREY)

# 18 SDR (umum)
s=new().head('BAB II · SOFTWARE-DEFINED RADIO','SDR adalah radio yang fungsinya diatur oleh software')
with s.g('alir',64,170,1152,200):
    B=[('Antena','kirim dan terima'),('RF front-end','penguat dan filter'),('ADC / DAC','analog ↔ digital'),('FPGA','olah sinyal awal'),('PC','software base station')]
    for k,(a_,b_) in enumerate(B):
        x=64+k*236; box(s,x,200,196,104,a_,b_,f=BLUE if k==4 else WHITE,c=WHITE if k==4 else INK)
        if k<4: s.l(x+200,252,x+232,252,BLUE,3,arr=True)
    s.t(64,322,'Bagian kiri adalah perangkat keras radio; semua pengolahan sinyal 5G dikerjakan software di PC.',19,c=GREY)
with s.g('sifat',64,390,1152,190):
    for k,(a_,b_) in enumerate([('Frekuensi fleksibel','Satu perangkat bisa dipakai di banyak pita, cukup diatur lewat software'),('Lebar pita dapat diatur','Menyesuaikan lebar kanal 5G yang dipakai'),('Terjangkau untuk riset','Fungsi radio diubah tanpa mengganti perangkat keras')]):
        x=64+k*400; s.l(x,394,x+352,394,BLUE if k==0 else INK,4 if k==0 else 2); s.t(x,408,a_,24,b=True,c=BLUE); s.t(x,446,b_,20,w=350,c=GREY)
with s.g('catatan',64,592,1152,70):
    s.r(64,596,6,60,GOLD); s.t(88,596,'SDR sudah banyak dipakai dalam penelitian jaringan 5G open-source.\nDiolah dari Analog Devices (n.d.).',20,lh=1.4)

# 19 spektrum (teori umum, tanpa pilihan)
s=new().head('BAB II · SPEKTRUM','Spektrum 5G terbagi menjadi low-band, mid-band, dan high-band')
def fx(f): return 100+(math.log10(f)-math.log10(100))/(math.log10(100000)-math.log10(100))*1080
with s.g('spektrum',64,150,1152,250):
    for f0,f1,n,c_ in [(410,1000,'Low-band','#DCE3FA'),(1000,6000,'Mid-band','#A9B8EC'),(24250,71000,'High-band','#6F86DB')]:
        x0,x1=round(fx(f0)),round(fx(f1)); s.r(x0,250,x1-x0,60,c_); s.t((x0+x1)/2,264,n,20,b=True,c=INK if c_!='#6F86DB' else WHITE,a='middle')
    for f0,f1,n in [(410,7125,'FR1: 410 MHz – 7,125 GHz'),(24250,71000,'FR2: 24,25 – 71 GHz')]:
        x0,x1=round(fx(f0)),round(fx(f1)); s.l(x0,226,x1,226,INK,2); s.l(x0,218,x0,234,INK,2); s.l(x1,218,x1,234,INK,2); s.t((x0+x1)/2,186,n,18,b=True,c=GREY,a='middle')
    s.l(100,330,1180,330,INK,2)
    for f,n in [(100,'100 MHz'),(1000,'1 GHz'),(10000,'10 GHz'),(100000,'100 GHz')]:
        x=round(fx(f)); s.l(x,330,x,340,INK,2); s.t(x,346,n,17,c=GREY,a='middle' if f not in (100,100000) else ('start' if f==100 else 'end'))
with s.g('sifat',64,400,1152,214):
    for k,(a_,r_,b_) in enumerate([('Low-band','di bawah 1 GHz','Jangkauan paling luas dan mudah menembus gedung, tetapi kanalnya sempit sehingga kapasitas kecil'),('Mid-band','sekitar 1 – 6 GHz','Kompromi jangkauan dan kapasitas; kanal bisa puluhan hingga 100 MHz'),('High-band (mmWave)','24 GHz ke atas','Kapasitas sangat besar, tetapi jangkauan pendek dan mudah terhalang')]):
        x=64+k*400; s.l(x,404,x+352,404,INK,2); s.t(x,418,a_,24,b=True,c=BLUE); s.t(x,452,r_,18,b=True,c=GREY); s.t(x,482,b_,19,w=350,c=GREY)
with s.g('ket',64,618,1152,46):
    s.t(64,620,'Makin tinggi frekuensi, makin lebar kanal yang tersedia tetapi makin pendek jangkauannya. Sumber: 3GPP (2026e).',17,c=GREY)
    s.t(64,646,'Riset nonkomersial dapat memperoleh izin spektrum tersendiri (Permenkominfo Nomor 7 Tahun 2021).',15,c=GREY)

# 20 virtualisasi
s=new().head('BAB II · VIRTUALISASI','Virtualisasi menjalankan beberapa server di satu mesin fisik')
with s.g('tumpuk',64,180,760,470):
    for i,(a_,b_) in enumerate([('VM-1','Core network\ncontrol plane'),('VM-2','Core network\nuser plane (UPF)'),('VM-3','Server\npengukuran')]):
        x=64+i*256; s.r(x,190,240,150,BLUE); s.t(x+20,202,a_,28,b=True,c=WHITE); s.t(x+20,250,b_,21,c=WHITE)
        s.r(x,348,240,58,'#C9D4F8'); s.t(x+120,363,'Sistem operasi Linux',19,b=True,a='middle')
    s.r(64,414,752,76,PALE); s.t(440,436,'Hypervisor',22,b=True,a='middle')
    s.r(64,498,752,76,'#E3E7EE'); s.t(440,520,'Server fisik kampus',22,b=True,a='middle')
    s.t(64,600,'Virtualisasi membagi satu server fisik menjadi beberapa mesin virtual yang terpisah.',19)
with s.g('samping',872,180,344,470):
    s.l(872,190,1216,190,BLUE,4); s.t(872,204,'Keuntungan',24,b=True); s.t(872,244,'Hemat server fisik\nMudah dicadangkan\nFungsi saling terpisah',22,lh=1.55,c=BLUE,b=True)
    s.l(872,388,1216,388,INK,2); s.t(872,402,'Kenapa radio tidak di VM?',24,b=True); s.t(872,444,'SDR harus terhubung langsung ke PC lewat USB dan berada di dekat lokasi pengujian.',21,w=340,c=GREY)
s.notes='[Dipa] Core network dijalankan pada VM di VMware ESXi (Cisco HyperFlex) di data center CVU.'

# 21 registrasi
s=new().head('BAB II · REGISTRASI DAN PDU SESSION','Smartphone melewati tiga tahap sebelum terhubung ke internet')
ent=['UE','gNB','AMF','AUSF/UDM','SMF','UPF']; ex=[120+i*132 for i in range(6)]
msg=[(0,1,'Koneksi radio',0),(0,2,'Minta registrasi',0),(2,3,'Cek kartu SIM',1),(2,0,'Otentikasi dua arah',1),(2,0,'Registrasi diterima',1),(0,2,'Minta sesi data',2),(2,4,'Buat sesi data',2),(4,5,'Siapkan jalur',2),(2,1,'Siapkan radio',2),(0,5,'Data mengalir ke internet',2)]
with s.g('ladder',64,130,772,540):
    for (a0,a1,f) in [(180,270,PALE),(270,412,'#F6F7F9'),(412,654,PALE)]: s.r(64,a0,772,a1-a0,f)
    for n,x in zip(ent,ex): s.r(x-54,132,108,40,BLUE); s.t(x,140,n,17,b=True,c=WHITE,a='middle'); s.l(x,172,x,654,'#9AA5BC',1.5,dash='4,4')
    ys=[214,258,308,354,400,450,492,536,580,630]
    for (a_,b_,t_,f),y in zip(msg,ys):
        tl=t_.startswith('Data'); sg=1 if b_>a_ else -1
        s.l(ex[a_]+2*sg,y,ex[b_]-3*sg,y,BLUE,3 if tl else 2,arr=True)
        mx=(ex[a_]+ex[b_])/2; lw=lebar(t_,17,tl); bg_=PALE if y<270 or y>412 else '#F6F7F9'
        s.r(round(mx-lw/2-3),y-25,round(lw+6),20,bg_); s.t(mx,y-27,t_,17,a='middle',b=tl)
with s.g('tahap',868,176,348,484):
    for (y,a_,b_) in [(184,'1  Registrasi','Smartphone (UE) meminta masuk ke jaringan lewat base station (gNB)'),(314,'2  Otentikasi','Core network memeriksa apakah kartu SIM terdaftar (5G-AKA)'),(444,'3  PDU session','SMF membuat sesi, UPF membuka jalur data ke internet')]:
        s.l(868,y,1216,y,BLUE,4); s.t(868,y+12,a_,24,b=True,c=BLUE); s.t(868,y+50,b_,19,w=340)
    s.t(868,620,'Disederhanakan dari 3GPP (2026a, 2026d)',15,c=GREY)
s.notes='[Dipa] Alur: permintaan registrasi, otentikasi 5G-AKA, security mode, registration accept, pembentukan PDU session, tunnel GTP-U. Waktu registrasi V1 diukur dari capture N2.'

# 22 throughput
s=new().head('BAB II · EVALUASI KINERJA','Throughput 5G ditentukan lebar pita, modulasi, dan jumlah layer')
with s.g('grafik',64,180,1152,310):
    for i,(n,k,v,c_) in enumerate([('Teori 64-QAM','20 MHz, 1 layer, 3GPP (2026h)',57.3,'#A9B8EC'),('Teori 256-QAM','20 MHz, 1 layer, 3GPP (2026h)',76.4,BLUE),('SDR sejenis','hasil ukur, Stoian et al. (2026)',28,'#A9B8EC')]):
        y=190+i*100; w=round(v*9); s.t(64,y+4,n,24,b=True,c=INK); s.t(64,y+40,k,17,c=GREY); s.r(320,y,w,68,c_); s.t(320+w+16,y+12,str(v).replace('.',',')+' Mbps',30,b=True,c=INK)
    s.l(320,182,320,476,INK,2)
with s.g('dasar',64,510,1152,150):
    for i,(a_,b_) in enumerate([('Lebar pita','kanal lebih lebar, throughput lebih besar'),('Modulasi','64-QAM 6 bit, 256-QAM 8 bit'),('Porsi downlink','TDD membagi waktu dengan uplink')]):
        x=64+i*400; s.l(x,514,x+352,514,INK,2); s.t(x,524,a_,28,b=True,c=BLUE); s.t(x,568,b_,20,w=360,c=GREY)
    s.t(64,632,'Efisiensi spektral = throughput ÷ lebar pita (bit/s/Hz). Contoh di atas memakai porsi downlink 70%.',17,c=GREY)
s.notes='[Albert] Persamaan throughput 3GPP: 1 layer, 64-QAM (Qm 6), 51 RB, porsi downlink 0,7 → 57,3 Mbps; bila 256-QAM 76,4 Mbps. Tanpa faktor TDD: 81,9 dan 109,2 Mbps. Target 30 Mbps sekitar separuhnya, sejalan dengan B210 yang mencatat 28 Mbps.'

bab('BAB III','Metode Pengerjaan','Bagaimana sistem dirancang, dibangun, dan diuji','[Dipa] Alur, rancangan, pengujian.')

# 24 alur
s=new().head('BAB III · ALUR PENGERJAAN','Pengerjaan dibagi menjadi enam fase berurutan')
F=[('Identifikasi masalah','Rumusan masalah'),('Studi literatur dan standar','Landasan dan target'),('Perancangan dan spesifikasi','Spesifikasi sistem'),('Verifikasi perangkat','Laporan verifikasi'),('Implementasi bertahap','Sistem terintegrasi'),('Pengujian dan pelaporan','Laporan akhir')]
with s.g('fase',64,190,1152,290):
    s.l(96,240,1106,240,BLUE,4)
    for i,(a_,o) in enumerate(F):
        x=64+i*194; s.c(x+36,240,36,BLUE); s.t(x+36,221,str(i+1),30,b=True,c=WHITE,a='middle',lh=1)
        s.t(x,296,a_,22,b=True,w=172,lh=1.25); s.t(x,374,'Hasil',15,b=True,c=BLUE); s.t(x,398,o,19,w=172,c=GREY)
with s.g('impl',64,510,1152,140):
    s.r(64,510,1152,136,PALE); s.t(92,520,'Fase 5 dimulai dari bagian tanpa radio. Bila desain belum disetujui atau integrasi gagal, diperbaiki dan diulang.',20,b=True)
    for i,t_ in enumerate(['Core network','User plane','Radio']):
        x=92+i*384; s.r(x,566,300,56,BLUE); s.t(x+150,580,t_,21,b=True,c=WHITE,a='middle')
        if i<2: s.l(x+310,594,x+374,594,BLUE,3,arr=True)
s.notes='[Dipa] Implementasi berurutan core → user plane → radio agar sumber kegagalan mudah dilokalisasi. Bila evaluasi belum sesuai, kembali ke fase sebelumnya.'

# 25 lokasi
s=new().head('BAB III · LOKASI','Pengerjaan berlangsung di dua kampus yang terhubung jaringan')
with s.g('foto',64,180,560,370):
    s.im('lab.jpg',64,180,560,314); s.t(64,506,'Laboratorium Sistem Komunikasi, Kampus Bukit Jimbaran',17,c=GREY)
with s.g('lok',672,180,544,380):
    for i,(ik,a_,b_) in enumerate([('cell-tower','Kampus Bukit Jimbaran','Radio: PC Linux dan perangkat SDR, sekaligus lokasi pembanding Wi-Fi'),('hard-drives','Kampus Sudirman, data center CVU','Core network dan server ukur: 3 VM di VMware ESXi')]):
        y=182+i*172; s.l(672,y,1216,y,BLUE,4); s.ic(ik,672,y+26,64); s.t(756,y+22,a_,25,b=True); s.t(756,y+62,b_,21,w=440,c=GREY)
with s.g('catatan',64,590,1152,70):
    s.r(64,590,1152,66,PALE); s.t(92,607,'PC di Kampus Bukit tersambung lewat **kabel LAN**, bukan Wi-Fi, agar hasil ukur 5G tidak terpengaruh.',21)
s.notes='[Dipa] Dua lokasi: core di data center CVU Kampus Sudirman, radio di Kampus Bukit. Dua semester. Akses ke VM melalui jaringan kampus atau aplikasi akses jarak jauh.'

# pemilihan komponen
s=new().head('BAB III · PEMILIHAN KOMPONEN','Setiap komponen dipilih lewat matriks berbobot')
K=[('Mode 5G','Standalone (SA)',390,[('NSA',280)]),('Core network','Open5GS',430,[('free5GC',370),('OAI CN5G',300)]),('RAN','srsRAN Project',445,[('OAI gNB',300)]),('Perangkat SDR','LibreSDR B220 Mini',485,[('USRP N310/N320',335),('RU komersial',195)]),('Spektrum','Pita n78',460,[('ISM',310),('n258',175)])]
def sx(v): return 420+v/500*740
with s.g('dot',64,160,1152,486):
    for v in (100,200,300,400,500): s.l(sx(v),176,sx(v),616,LINE,1); s.t(sx(v),620,str(v),15,c=GREY,a='middle')
    for i,(k,a_,v,alt) in enumerate(K):
        y=218+i*86
        if i<4: s.l(64,y+46,1216,y+46,LINE,1)
        s.t(64,y-32,k,17,c=GREY); s.t(64,y-10,a_,24,b=True,c=BLUE)
        s.l(sx(alt[-1][1]),y,sx(v),y,'#A9B8EC',3)
        for n,av in alt: s.c(sx(av),y,9,WHITE,GREY,3); s.t(sx(av),y+12,f'{n} {av}',15 if n!='OAI CN5G' else 14,c=GREY,a='middle')
        s.c(sx(v),y,17,BLUE); s.t(sx(v)+26,y-16,str(v),24,b=True,c=BLUE)
with s.g('ket',64,648,1152,26): s.t(64,650,'Skor maksimum 500 dari studi literatur dan dokumentasi resmi. Contoh: n78 unggul karena termasuk mid-band dan didukung SDR serta smartphone 5G.',15,c=GREY)
s.notes='[Dipa] SA: seluruh prosedur 5G tanpa jangkar 4G. Open5GS: dokumentasi lengkap dan ringan. srsRAN: log jelas, YAML, dukungan UHD matang. LibreSDR: AD9361 sama dengan B210, harga jauh lebih rendah. n78: didukung SDR dan smartphone. Nilai adalah penilaian tim, dikonfirmasi pada B-200.'

# SDR terpilih
s=new().head('BAB III · PERANGKAT RADIO','LibreSDR B220 Mini: menjangkau n78, harga terjangkau')
with s.g('foto',64,180,640,400):
    s.im('libresdr.png',64,180,640,350); s.t(64,542,'LibreSDR B220 Mini. Sumber: LibreSDR (n.d.), Analog Devices (n.d.)',15,c=GREY)
with s.g('spek',752,180,464,400):
    for i,(a_,b_) in enumerate([('70 MHz – 6 GHz','rentang frekuensi, mencakup pita 5G n78'),('56 MHz','lebar pita maksimum, kami memakai 20 MHz'),('2 TX, 2 RX','dua kanal kirim dan dua kanal terima'),('USB 3.0','langsung tersambung ke PC lab')]):
        y=182+i*98; s.l(752,y,1216,y,INK if i==0 else LINE,2); s.t(752,y+8,a_,32,b=True,c=BLUE); s.t(752,y+56,b_,19,c=GREY)
with s.g('catatan',64,592,1152,70):
    s.r(64,596,6,60,GOLD); s.t(88,596,'Rancangannya mengacu pada USRP B210 yang sudah banyak dipakai dalam penelitian.\nPerangkat diuji lebih dulu sebelum dipakai di jaringan.',20,lh=1.4)
s.notes='[Albert] LibreSDR meniru desain USRP B210 dengan transceiver yang sama (AD9361). Belum ada datasheet resmi; sumber terdekat adalah panduan penjual. Image FPGA khusus B220 Mini dinamai usrp_b210_fpga.bin lalu dicek dengan uhd_usrp_probe. B210 Mini dan B220 Mini berbeda: XC7A100T + AD9363 vs XC7A200T + AD9361.'

# 27 arsitektur
s=new().head('BAB III · ARSITEKTUR SISTEM','Core network di data center CVU, radio di Kampus Bukit')
with s.g('arsitektur',64,130,1152,540):
    s.r(64,214,1152,196,PALE); s.t(84,222,'Data center CVU, Kampus Sudirman',18,b=True,c=BLUE)
    s.r(64,470,1152,186,PALE); s.t(1196,478,'Laboratorium, Kampus Bukit Jimbaran',18,b=True,c=BLUE,a='end')
    box(s,510,134,260,54,'Internet',st=GREY)
    for x,a_,b_ in [(110,'VM-1  Control plane','Open5GS, data pelanggan'),(510,'VM-2  User plane','UPF, jalur ke internet'),(910,'VM-3  Server ukur','uji kecepatan, monitoring')]: box(s,x,270,260,110,a_,b_,f=BLUE,c=WHITE)
    for x,a_,b_ in [(110,'PC gNB','srsRAN di Ubuntu'),(510,'LibreSDR B220 Mini','radio n78, 20 MHz'),(910,'Smartphone 5G','SIM terprogram')]: box(s,x,520,260,104,a_,b_)
    s.l(640,268,640,192,BLUE,3,both=True); s.t(1196,428,'jaringan kampus (kabel LAN)',17,c=GREY,a='end'); s.t(656,222,'N6',17,b=True,c=BLUE)
    s.l(372,325,508,325,BLUE,3,both=True); s.t(440,290,'N4 kontrol',16,b=True,c=BLUE,a='middle'); s.t(440,308,'PFCP · UDP 8805',12,c=GREY,a='middle')
    s.l(772,325,908,325,BLUE,3,both=True); s.t(840,294,'N6',16,b=True,c=BLUE,a='middle')
    s.l(200,382,200,518,BLUE,3,both=True); s.t(212,410,'N2 sinyal kontrol',17,b=True,c=BLUE); s.t(212,430,'NGAP · SCTP 38412',12,c=GREY)
    s.l(330,518,600,384,BLUE,3,both=True); s.t(500,436,'N3 data pengguna',17,b=True,c=BLUE); s.t(500,456,'GTP-U · UDP 2152',12,c=GREY)
    s.l(372,572,508,572,BLUE,3,both=True); s.t(440,541,'USB 3.0',16,b=True,c=BLUE,a='middle')
    s.l(772,572,908,572,BLUE,3,both=True,dash='8,4'); s.t(840,541,'radio n78',16,b=True,c=BLUE,a='middle'); s.t(840,582,'+ atenuator 30 dB',11,c=GREY,a='middle'); s.t(840,596,'(bila perlu)',11,c=GREY,a='middle')
s.notes='[Dipa] Base station tidak di VM karena USB passthrough SDR terbatas, SDR harus dekat pengguna, dan sample mentah butuh 550–740 Mbps per arah dengan waktu ketat. Penambahan sumber daya VM dan pembukaan port diajukan resmi lewat prodi ke Direktorat Transformasi Digital.'

# 28 parameter
s=new().head('BAB III · KONFIGURASI','Satu set parameter dipakai sama di semua komponen')
s.tbl('param',72,170,[(260,'Parameter'),(400,'Nilai rencana')],[['Mode dan pita','Standalone, n78 TDD'],['Frekuensi tengah','3540 MHz'],['Bandwidth','20 MHz'],['Jarak subcarrier','30 kHz'],['Jumlah layer antena','1 (tanpa MIMO)'],['Kode jaringan (PLMN)','001/01, kode jaringan uji'],['Alamat IP perangkat','10.45.0.0/16'],['Spesifikasi tiap VM','2 vCore, 4 GB RAM, 30 GB']],20,56)
with s.g('ue',800,176,416,440):
    s.l(800,206,1216,206,BLUE,4); s.t(800,220,'Perangkat uji (UE)',24,b=True)
    s.ic('device-mobile',796,264,56); s.t(864,262,'Smartphone 5G',24,b=True,c=BLUE); s.t(864,298,'yang mendukung pita n78 dan mode Standalone',20,w=350)
    s.l(800,390,1216,390,INK,2); s.t(800,404,'Cadangan',24,b=True); s.t(800,444,'Modem 5G atau simulator UERANSIM, bila smartphone tidak dapat tersambung',20,w=410,c=GREY)
s.notes='[Albert] Satu parameter yang tidak cocok antarberkas adalah penyebab gagal tersulit dilacak, jadi konsistensinya diperiksa sebelum deployment. AMF (N2): VM-1 SCTP 38412. UPF (N3): VM-2 UDP 2152.'

# 29 target
s=new().head('BAB III · TARGET UNJUK KERJA','Target diturunkan dari teori dan implementasi sejenis')
s.tbl('target',72,176,[(240,'Parameter'),(250,'Target'),(200,'Acuan teori'),(220,'Implementasi sejenis'),(226,'Wi-Fi kampus')],[['Throughput downlink','{{> 30 Mbps}}','57,3 Mbps','28 Mbps (B210)','9,33 Mbps (UDP)'],['Latensi segmen 5G (RTT)','{{< 35 ms}}','–','32,87 ms','rata-rata 49 ms, maks. 611 ms'],['Packet loss','{{< 0,1%}}','0,1% (acuan 3GPP)','–','0,036% (UDP)'],['Efisiensi spektral','{{≥ 1,5 bit/s/Hz}}','≈ 2,9 bit/s/Hz','≈ 1,4 bit/s/Hz (B210)','–']],22,94)
with s.g('sumber',64,608,1152,56): s.t(64,604,'RTT segmen 5G ≈ RTT total (UE ke VM-3) − RTT jalur LAN antarkampus (PC gNB ke VM-3).',16,b=True); s.t(64,628,'Sumber: 3GPP; Stoian et al. (2026); Zhou et al. (2025); pengukuran tim 21 Oktober 2026. Target waktu registrasi dan ketersediaan ditetapkan saat perancangan.',14,w=1150,c=GREY)
s.notes='[Albert] Sample rate sekitar 23 Msps per kanal pada 20 MHz, jauh di bawah batas USB 3.0. Ketersediaan: 99% selama 24 jam = toleransi henti ±14,4 menit, interval cek 60 s → maksimal 14 kegagalan. Final di B-200.'

# 30 variabel
s=new().head('BAB III · VARIABEL UJI','Yang diubah, yang diamati, dan yang dijaga tetap')
with s.g('var',64,180,1152,460):
    for i,(k,a_,b_,c_) in enumerate([('Bebas','Yang diubah','Protokol TCP dan UDP\nModulasi 64-QAM dan 256-QAM\nPola downlink dan uplink (TDD)\nJumlah perangkat, 1–3\nAtenuator, dengan dan tanpa',BLUE),('Terikat','Yang diamati','Waktu registrasi\nThroughput\nLatensi (RTT)\nPacket loss\nKeamanan dan ketersediaan',BLUE),('Kontrol','Yang dijaga tetap','Frekuensi 3540 MHz\nBandwidth 20 MHz\nIdentitas jaringan\nSpesifikasi VM dan PC\nVersi software, gain SDR',GREY)]):
        x=64+i*400; s.l(x,188,x+352,188,c_,4); s.t(x,204,a_,18,c=GREY); s.t(x,230,'Variabel '+k.lower(),30,b=True,c=c_); s.t(x,298,b_,22,lh=2.3)
s.notes='[Albert] Variabel bebas diatur, terikat diamati, kontrol dijaga tetap dan dicatat sebelum setiap sesi.'

# 31 pengujian
s=new().head('BAB III · RENCANA PENGUJIAN','Delapan pengujian memvalidasi sistem terhadap target')
s.tbl('uji',72,130,[(80,'Kode'),(350,'Pengujian'),(424,'Target'),(286,'Pengulangan')],[['V1','Waktu registrasi','Ditetapkan saat perancangan','10 kali'],['V2','Throughput dan efisiensi spektral','> 30 Mbps dan ≥ 1,5 bit/s/Hz','5 kali per konfigurasi'],['V3','Latensi segmen 5G (RTT)','Rata-rata < 35 ms','1.000 paket × 3 sesi'],['V4','Packet loss','< 0,1%','10.000 paket'],['V5','Perangkat simultan','Semua registrasi dan mengirim data','3 kali'],['V6','Otentikasi dan kerahasiaan','Semua berhasil, identitas tidak terbaca','20 percobaan, 3 tangkapan data'],['V7','Ketersediaan layanan','Ditetapkan saat perancangan','24 jam'],['V8','Perbandingan dengan Wi-Fi','Lebih konsisten pada kondisi setara','3 sesi per jaringan']],20,60)
s.notes='[Albert] Urutan: jalur tanpa radio (UERANSIM), user plane, radio, lalu ketersediaan dan perbandingan Wi-Fi. Perbandingan Wi-Fi memakai server VM-3, lokasi, perangkat, dan waktu yang sama.'

# 32 risiko
s=new().head('BAB III · RISIKO','Lima risiko utama sudah punya rencana mitigasi')
s.tbl('risiko',72,130,[(440,'Risiko'),(700,'Mitigasi')],[['Port antarkampus tertutup','Surat resmi ke Direktorat Transformasi Digital, lalu uji port'],['Smartphone tidak tersambung','Modem 5G atau simulator UERANSIM sebagai cadangan'],['Frekuensi SDR kurang akurat','Uji dulu, tambah sumber clock eksternal bila diperlukan'],['SDR terlambat datang','Core network diuji lebih dulu dengan simulator UERANSIM'],['Izin pita 3,5 GHz','Uji dalam ruangan, daya rendah, dikonfirmasi ke pembimbing']],21,78)
with s.g('aman',64,580,1152,80):
    s.r(64,580,1152,76,PALE); s.ic('shield-check',88,596,44); s.t(150,588,'**Keandalan:** layanan dirancang pulih otomatis dan dipantau berkala.\n**Keamanan:** data rahasia kartu SIM disimpan terpisah dan tidak dipublikasikan.',19,lh=1.5)
s.notes='[Dipa] Status saat ini: VM dapat dijangkau dari Wi-Fi kampus (ping 0% hilang, port 22 terbuka, 2 Desember 2026); login SSH dan port 38412/2152 belum diuji. Jangan klaim sistem sudah berjalan.'

# RAB
s=new().head('BAB III · ANGGARAN','Total biaya Rp7.792.461, sebagian besar untuk SDR')
R=[('LibreSDR B220 Mini',5400000),('Kartu SIM sysmoISIM-SJA5 (10 kartu, sudah tersedia)',1856400),('Kabel koaksial RG316 (isi 5)',317950),('Atenuator VAT-30+ 30 dB',218111)]
assert sum(v for _,v in R)==7792461
with s.g('rab',64,170,760,490):
    for i,(n,v) in enumerate(R):
        y=180+i*92; s.t(64,y,n,21,b=i==0); s.t(820,y,'Rp'+f'{v:,}'.replace(',','.'),22,b=True,a='end'); s.r(64,y+38,756,22,'#EEF0F4'); s.r(64,y+38,round(756*v/5400000),22,BLUE if i==0 else '#8FA3E6')
    s.l(64,560,820,560,INK,2); s.t(64,580,'Total',30,b=True); s.t(820,572,'Rp7.792.461',42,b=True,c=BLUE,a='end')
with s.g('sisi',872,180,344,480):
    s.l(872,184,1216,184,BLUE,4); s.t(872,198,'Rp0 dari aset kampus',24,b=True); s.t(872,238,'VM, PC lab, smartphone, dan perangkat lunak open-source',20,w=340,c=GREY)
    s.l(872,330,1216,330,INK,2); s.t(872,344,'Dibeli bila perlu',24,b=True); s.t(872,384,'Antena, modem 5G, dan sumber clock eksternal',20,w=340,c=GREY)
    s.l(872,476,1216,476,INK,2); s.t(872,490,'Sumber dana',24,b=True); s.t(872,530,'Hibah Penelitian Fundamental Unud',20,w=340,c=GREY)

# 33 jadwal
s=new().head('BAB III · JADWAL','Pekerjaan direncanakan selesai dalam 27 minggu')
F=[('1','Identifikasi masalah',2),('2','Studi literatur',3),('3','Perancangan dan spesifikasi',3),('4','Verifikasi perangkat',2),('5a','Implementasi core network',3),('5b','Implementasi user plane',2),('5c','Implementasi radio',4),('6a','Pengujian dan pengambilan data',4),('6b','Analisis, laporan, seminar',4)]
assert sum(f[2] for f in F)==27
with s.g('gantt',64,130,1152,530):
    u=28; x0=456
    for w in (1,5,10,15,20,25,27): s.t(x0+(w-.5)*u,140,str(w),16,c=GREY,a='middle')
    s.t(64,140,'Minggu ke- (angka di batang = lama minggu)',16,c=GREY,b=True); s.l(64,170,x0+27*u,170,INK,2)
    m=0
    for i,(k,n,d) in enumerate(F):
        y=182+i*52
        if i: s.l(64,y-7,x0+27*u,y-7,LINE,1)
        s.t(64,y+4,k,20,b=True,c=BLUE); s.t(110,y+4,n,20); s.r(x0+m*u,y,d*u,38,BLUE if k[0]=='5' else '#A9B8EC'); s.t(x0+m*u+d*u/2,y+6,str(d),17,b=True,c=WHITE if k[0]=='5' else INK,a='middle'); m+=d
    s.t(64,644,'**Mitigasi jadwal:** kartu SIM sudah tersedia; pemesanan SDR diproses awal agar paralel dengan implementasi VM-1 dan VM-2.',16)
s.notes='[Dipa] Core dan user plane dikerjakan tanpa menunggu radio, sehingga keterlambatan atenuator, kabel, atau kartu SIM tidak menghentikan pekerjaan.'

# 35 penutup
s=new('ending',bg=BLUE)
with s.g('motif',760,60,520,600):
    rings(s,1150,360,[70,150,230,310,390]); s.ic('cell-tower',1090,300,120,WHITE)
s.t(1216,682,str(s.no),13,c=WHITE,a='end')
with s.g('tutup',64,180,690,440):
    s.t(64,190,'Terima kasih',84,c=WHITE,b=True,lh=1.1); s.r(64,306,96,5,GOLD)
    s.t(64,336,'Jaringan 5G privat yang bisa dibangun, diukur, dan dipelajari langsung oleh mahasiswa Teknik Elektro Udayana.',26,w=640,c=WHITE,lh=1.45)
    s.t(64,490,'Mohon masukan dan arahan Bapak/Ibu penguji.',22,c=GOLD,b=True)
s.notes='[Dipa] Buka sesi tanya jawab. Pembagian menjawab: core network ke Dipa, user plane dan Wi-Fi ke Wahyu, radio, SDR, dan pengujian ke Albert.'
