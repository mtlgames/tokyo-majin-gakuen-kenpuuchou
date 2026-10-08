import sys
from PIL import Image, ImageDraw
ims = [Image.open(f) for f in sys.argv[2:]]
W = sum(i.width for i in ims); H = max(i.height for i in ims) + 14
m = Image.new('RGB', (W, H), 'white'); x = 0; d = ImageDraw.Draw(m)
for f, i in zip(sys.argv[2:], ims):
    m.paste(i, (x, 14)); d.text((x + 2, 1), f[:40], fill='black'); x += i.width
m.save(sys.argv[1])
