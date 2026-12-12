from pptx.enum.text import PP_ALIGN
import json,sys
from pptx import Presentation
p=Presentation('out.pptx'); from catatan import C; N=[f'[{a}] {d}' for a,b,c,d in C]; assert len(N)==len(p.slides)
k=0
def lurus(shs):
    global k
    for s in shs:
        if s.shape_type==6: lurus(s.shapes); continue
        if s.has_text_frame and s.text_frame.text.strip() and s.name.startswith('TextBox'):
            e=max(int(s.width*.25),190500); al=s.text_frame.paragraphs[0].alignment; W=12192000
            if al==PP_ALIGN.RIGHT: d=min(e,s.left); s.left,s.width=s.left-d,s.width+d
            elif al==PP_ALIGN.CENTER: d=min(e//2,s.left,W-s.left-s.width); s.left,s.width=s.left-d,s.width+2*d
            else: s.width=s.width+max(0,min(e,W-s.left-s.width))
            continue
        if s._element.tag.endswith('}sp') and 'Line' in s.name:
            if s.height<=9525 and s.height: s._element.spPr.xfrm.ext.cy=0; k+=1
            if s.width<=9525 and s.width: s._element.spPr.xfrm.ext.cx=0; k+=1
for s,n in zip(p.slides,N):
    s.notes_slide.notes_text_frame.text=n; lurus(s.shapes)
p.core_properties.title='Seminar Usulan Capstone Project'
p.save('out.pptx'); print('garis diluruskan',k)
