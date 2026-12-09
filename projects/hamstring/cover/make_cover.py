"""FUTURE cover for the hamstring video: a native-res 3D hologram render (BodyParts3D leg, hamstrings glowing red)
with the headline on top. No photo of the owner available. Run from the project dir."""
import sys; sys.path.insert(0, '../../editor')
from PIL import Image, ImageDraw
import future as F
W = 1080
def build(src, y1, y2, yr, out):
    c = Image.open(src).convert('RGBA'); H = c.height
    def put(L, cy, maxw=1000):
        if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
        c.alpha_composite(L, (int((W - L.width) / 2), int(cy - L.height / 2)))
    put(F.word_layer('TORE MY HAMSTRING', 92), y1)
    put(F.word_layer('BACK IN 4 WEEKS', 132), y2)
    d = ImageDraw.Draw(c); f = F.mono(40); s = 'GRADE 2 TEAR · 10 M FROM THE LINE'; tw = d.textlength(s, font=f)
    d.text(((W - tw) / 2, yr), s, font=f, fill=(255, 120, 128), stroke_width=4, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)
build('cover/r3d_916.png', 300, 430, 1640, 'cover/cover_916.jpg')
build('cover/r3d_34.png', 200, 330, 1300, 'cover/cover_34.jpg')
