# assemble les trois prises de resto_vue.js : python resto_vue.py <nom des prises> <sortie.webp>
import sys
from PIL import Image
n, s = sys.argv[1:]
o = Image.new('RGB', (2400, 1088))
for i in range(3): o.paste(Image.open('%s_%d.png' % (n, i)).convert('RGB').crop((0, 5, 800, 1093)), (800 * i, 0))
o.save(s, quality=82)
