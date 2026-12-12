# -*- coding: utf-8 -*-
from catatan import C
from collections import Counter
F="../presentasi/Persiapan Seminar Proposal.md"
t=open(F,encoding='utf-8').read()
f=lambda v:f'{v//60}:{v%60:02d}'
d=Counter()
for p,_,s,_ in C:d[p]+=s
tot=sum(d.values())
skip=[2,3,7,10,12,14,15,17,18,20,21,23,25,26,28,30,32,34,35,36]
sisa=tot-sum(C[i-1][2] for i in skip)
tab='\n'.join(f'| {i} | {b} | {a} | {f(s)} |' for i,(a,b,s,_) in enumerate(C,1))
nas='\n\n'.join(f'**Slide {i}, {b} ({a})**\n{n}' for i,(a,b,s,n) in enumerate(C,1))
s1=f'''## 1. Pembagian slide dan waktu

Berkas yang dipakai: **PPT Seminar Proposal Capstone FINAL.pptx** (36 slide).

Batas waktu dari panitia belum diketahui. Rencana di bawah sekitar {round(tot/60)} menit. Bila batasnya 10 menit, lewati slide {', '.join(map(str,skip))}, sehingga tersisa sekitar {round(sisa/60)} menit. Cara loncat saat presentasi: ketik nomor slide lalu Enter.

| No | Slide | Pembicara | Waktu |
|---|---|---|---|
{tab}

Perkiraan total: Dipa {f(d["Dipa"])}, Wahyu {f(d["Wahyu"])}, Albert {f(d["Albert"])}.

## 2. Aturan menjawab'''
a=t.index('## 1. ');b=t.index('## 2. Aturan menjawab')+len('## 2. Aturan menjawab')
t=t[:a]+s1+t[b:]
def g(x,y):
    global t
    assert t.count(x)==1,(t.count(x),x); t=t.replace(x,y)
g('- TCP gagal (broken pipe),','- uji TCP berhenti sebelum selesai,')
g('- ping ke ketiga VM 0% hilang,','- ping ke ketiga VM berhasil tanpa paket hilang,')
g('- Image FPGA bawaan UHD tidak bisa dipakai. Image khusus B220 Mini dari komunitas dinamai `usrp_b210_fpga.bin`, lalu perangkat dicek dengan `uhd_usrp_probe`.','- Kalau ditanya cara mengujinya: kami memasang firmware khusus B220 Mini dari komunitas, lalu memeriksa apakah PC mengenali perangkatnya.')
g('**Anggarannya dari mana dan kenapa SDR paling mahal?**\n','**Anggarannya dari mana dan kenapa SDR paling mahal?**\n- Rinciannya ada di slide anggaran dan Lampiran C laporan.\n')
g('Image FPGA keduanya tidak bisa ditukar.','Firmware keduanya tidak bisa ditukar.')
g('Inti dan user plane sudah bisa diuji','Core network dan user plane bisa diuji')
g('rata-rata 28 Mbps turun di 20 MHz','rata-rata 28 Mbps downlink di 20 MHz')
g('Mengirim sample mentah butuh','Mengirim sinyal radio mentah ke server butuh')
g('Kepala GTP-U menambah panjang paket.','Tunnel GTP-U menambah panjang paket.')
g('jika port N2/N3' if 'jika port N2/N3' in t else 'Bagaimana kalau port N2/N3 antarkampus ditutup?','Bagaimana kalau port antarkampus ditutup?')
a=t.index('## 4. ');b=t.index('## 5. ')
t=t[:a]+'''## 4. Persiapan terakhir

**Hari ini, 10 Desember:**

1. Tanya panitia: batas waktu presentasi, dan apakah laptop atau proyektor disediakan.
2. Latihan penuh sekali sambil direkam dan dicatat waktunya.
3. Latihan tanya jawab. Satu orang menjadi penguji dan memilih pertanyaan dari bagian 3. Jawaban sekitar 30 detik.
4. Buka PPT di laptop yang akan dipakai, pastikan tampilannya benar.

**Besok, 11 Desember, yang dibawa:**

- PPT FINAL dan cadangan PDF di flashdisk dan HP.
- Laporan v19.
- Pena dan kertas untuk mencatat saran.

'''+t[b:].rstrip()+'\n\n## 6. Naskah tiap slide\n\nNaskah ini sama dengan catatan pembicara di PPT. Sampaikan dengan bahasa sendiri, jangan dibaca.\n\n'+nas+'\n'
open(F,'w',encoding='utf-8').write(t)
print(tot/60,sisa/60)
