# -*- coding: utf-8 -*-
import os,re,html
from PIL import ImageFont, Image
INK,BLUE,PALE,GOLD,GREY,LINE,WHITE,RED='#14171F','#1E40C8','#EDF1FD','#F2B200','#59616E','#D5DAE3','#FFFFFF','#C8372D'
FD='C:/Windows/Fonts/'
_c={}
def font(b,sz):
    k=(b,sz)
    if k not in _c:_c[k]=ImageFont.truetype(FD+('arialbd.ttf' if b else 'arial.ttf'),int(sz*4))
    return _c[k]
def lebar(t,sz,b=False): return font(b,sz).getlength(t)/4*1.03
def runs(s,b0,c0):
    """**tebal**, {{biru}}, _miring_ """
    out=[]
    for p in re.split(r'(\*\*.+?\*\*|\{\{.+?\}\}|__.+?__)',s):
        if not p: continue
        if p[:2]=='**': out.append((p[2:-2],True,c0,False))
        elif p[:2]=='{{': out.append((p[2:-2],True,BLUE,False))
        elif p[:2]=='__': out.append((p[2:-2],b0,c0,True))
        else: out.append((p,b0,c0,False))
    return out
def wrap(s,sz,w,b=False,c=INK):
    lines=[]
    for par in s.split('\n'):
        toks=[(m,)+r[1:] for r in runs(par,b,c) for m in re.findall(r'\s*\S+|\s+$',r[0])]
        cur=[];cw=0
        for t in toks:
            tw=lebar(t[0],sz,t[1])
            if w and cur and cw+tw>w:
                lines.append(cur);cur=[];cw=0;t=(t[0].lstrip(),)+t[1:];tw=lebar(t[0],sz,t[1])
            cur.append(t);cw+=tw
        lines.append(cur)
    return lines
def esc(t): return html.escape(t,quote=False)
class S:
    n=0
    def __init__(s,role='content',bg=WHITE):
        S.n+=1; s.role=role; s.b=[]; s.mk=set(); s.notes=''; s.defs=''; s.k=0; s.no=S.n
        s.b.append(f'<rect id="bg" data-pptx-role="background" x="0" y="0" width="1280" height="720" fill="{bg}"/>')
    def add(s,x): s.b.append(x)
    def g(s,id,x,y,w,h):
        s.b.append(f'<g id="{id}" data-pptx-bounds="{x} {y} {w} {h}">'); return s
    def __enter__(s): return s
    def __exit__(s,*a): s.b.append('</g>')
    def t(s,x,y,txt,sz=22,w=None,c=INK,b=False,a='start',lh=1.36,track=0):
        """y = tepi atas kotak teks; kembalikan y bawah"""
        L=wrap(txt,sz,w,b,c); step=round(sz*lh,1)
        o=[f'<text x="{x}" y="{round(y+sz*0.98,1)}" font-size="{sz}" fill="{c}" font-weight="{"bold" if b else "normal"}"'+(f' text-anchor="{a}"' if a!='start' else '')+(f' letter-spacing="{track}"' if track else '')+'>']
        for i,l in enumerate(L):
            o.append(f'<tspan x="{x}" dy="{0 if i==0 else step}">')
            m=[]
            for r in l:
                if m and m[-1][1:]==list(r[1:]): m[-1][0]+=r[0]
                else: m.append([*r])
            for t_,bb,cc,it in m:
                at=''
                if bb!=b: at+=' font-weight="bold"'
                if cc!=c: at+=f' fill="{cc}"'
                if it: at+=' font-style="italic"'
                o.append(f'<tspan{at}>{esc(t_)}</tspan>' if at else esc(t_))
            o.append('</tspan>')
        o.append('</text>'); s.b.append(''.join(o))
        return y+step*len(L)
    def r(s,x,y,w,h,f=PALE,rx=0,st=None,sw=1.5,dash=None):
        s.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"'+(f' rx="{rx}"' if rx else '')+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def c(s,x,y,r,f=BLUE,st=None,sw=2,op=None):
        s.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+(f' stroke-opacity="{op}"' if op else '')+'/>')
    def l(s,x1,y1,x2,y2,c=LINE,sw=1.5,arr=False,dash=None,both=False):
        m=''
        if arr or both:
            s.mk.add(c); m=f' marker-end="url(#m{c[1:]})"'
            if both: m+=f' marker-start="url(#m{c[1:]})"'
        s.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+m+'/>')
    def p(s,d,c=LINE,sw=2,arr=False,dash=None):
        m=''
        if arr: s.mk.add(c); m=f' marker-end="url(#m{c[1:]})"'
        s.b.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+m+'/>')
    def ic(s,n,x,y,z=44,c=BLUE): s.b.append(f'<use data-icon="phosphor-duotone/{n}" x="{x}" y="{y}" width="{z}" height="{z}" fill="{c}"/>'); ICONS.add(n)
    def im(s,f,x,y,w,h,par='xMidYMid meet'):
        s.b.append(f'<image href="../images/{f}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{par}"/>')
    def head(s,kick,title):
        with s.g('header',64,36,1152,92 if len(wrap(title,34,1110,True))==1 else 128):
            s.t(64,40,kick,16,c=BLUE,b=True)
            s.t(64,70,title,34,w=1110,b=True,lh=1.22)
        with s.g('footer',64,678,1152,28):
            s.t(64,682,'Seminar Usulan Capstone Project · Teknik Elektro Universitas Udayana',13,c=GREY)
            s.t(1216,682,str(s.no),13,c=GREY,a='end')
        return s
    def tbl(s,id,x,y,cols,rows,sz=18,rh=52,hi=None,hh=36):
        W=sum(c[0] for c in cols)
        with s.g(id,x-8,y,W+16,hh+rh*len(rows)+4):
            if hi is not None: s.r(x-8,y+hh+rh*hi,W+16,rh,PALE)
            cx=x
            for w,h,*a in cols:
                al=a[0] if a else 'start'
                s.t(cx if al=='start' else (cx+w/2 if al=='middle' else cx+w),y+4,h,16,c=GREY,b=True,a=al); cx+=w
            s.l(x-8,y+hh,x+W+8,y+hh,INK,2)
            for i,row in enumerate(rows):
                cx=x; ry=y+hh+rh*i
                if i: s.l(x-8,ry,x+W+8,ry,LINE,1)
                for j,(w,h,*a) in enumerate(cols):
                    al=a[0] if a else 'start'; v=row[j]; b=(j==0)
                    L=len(wrap(v,sz,w-16,b)); step=sz*1.28
                    s.t(cx if al=='start' else (cx+w/2 if al=='middle' else cx+w),round(ry+(rh-step*L)/2-sz*.05,1),v,sz,w=w-16,b=b,a=al,lh=1.28); cx+=w
    def svg(s):
        d=s.defs+''.join(f'<marker id="m{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{c}"/></marker>' for c in sorted(s.mk))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" lang="id-ID" font-family="Arial" data-pptx-page-role="{s.role}">'+(f'<defs>{d}</defs>' if d else '')+'\n'+'\n'.join(s.b)+'\n</svg>'
ICONS=set()
