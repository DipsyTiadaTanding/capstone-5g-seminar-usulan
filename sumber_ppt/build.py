import os,glob,shutil,json
from PIL import Image
import lib, slides2
P=os.path.abspath(glob.glob('projects/sempro_*')[0]); M='../media19/'
os.makedirs(P+'/images',exist_ok=True); os.makedirs(P+'/icons/phosphor-duotone',exist_ok=True)
for a,b in [('image1.png','logo.png'),('image3.jpg','lab.jpg'),('image11.png','open5gs.png'),('image12.png','free5gc.png'),('image13.png','oai.png'),('image14.png','srsran.png'),('image4.jpg','rssi.png')]:
    Image.open(M+a).save(P+'/images/'+b)
for q in glob.glob('foto_*.png'): shutil.copy(q,P+'/images/')
shutil.copy(glob.glob(M+'image27.*')[0],P+'/images/libresdr.png')
for n in lib.ICONS: shutil.copy(os.path.expanduser(f'~/.claude/skills/ppt-master/templates/icons/phosphor-duotone/{n}.svg'),P+'/icons/phosphor-duotone/')
for f in glob.glob(P+'/svg_output/*'): os.remove(f)
for i,s in enumerate(slides2.D,1): open(f'{P}/svg_output/{i:02d}_slide.svg','w',encoding='utf-8').write(s.svg())
json.dump([s.notes for s in slides2.D],open('notes.json','w',encoding='utf-8'))
print(len(slides2.D),P)
