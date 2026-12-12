import sys
from PIL import Image
d,o=sys.argv[1:3]; N=sys.argv[3:]
W=Image.new('RGB',(1640,468*((len(N)+1)//2)))
for i,n in enumerate(N): W.paste(Image.open(f'{d}/Slide{n}.PNG').convert('RGB').resize((816,459)),(i%2*824,i//2*468))
W.save(o)
