"""Stick-figure drawing kit: wobbly lines, people, coins, notes, boxes. Canvas is 540 x 960."""
import cairo, math, random
W, H = 540, 960
INK, RED, GREEN, GOLD, BLUE, GREY, PAPER, WHITE = [tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4)) for h in
    ("1b1b1f", "e0382c", "1c9a5b", "ffb81c", "2f6fed", "b4b2aa", "faf6ec", "ffffff")]
ease = lambda x: 1 - (1 - min(1, max(0, x)))**3
pop = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 + 2.2*(x-1)**3 + 1.2*(x-1)**2
class Pen:
    def __init__(s, surface, seed):
        s.c = cairo.Context(surface); s.c.set_line_cap(1); s.c.set_line_join(1); s.r = random.Random(seed)
    def j(s, a=1.3): return s.r.uniform(-a, a)
    def poly(s, pts, col=INK, w=5, fill=None, close=False):
        c = s.c; c.new_path()
        for i, (x, y) in enumerate(pts): (c.line_to if i else c.move_to)(x + s.j(), y + s.j())
        if close: c.close_path()
        if fill: c.set_source_rgb(*fill); c.fill_preserve()
        if w: c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        c.new_path()
    def line(s, x, y, a, b, col=INK, w=5): s.poly([(x, y), ((x+a)/2, (y+b)/2), (a, b)], col, w)
    def box(s, x, y, w, h, fill=WHITE, col=INK, lw=5): s.poly([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], col, lw, fill, True)
    def oval(s, x, y, rx, ry=None, fill=WHITE, col=INK, w=5):
        ry = ry or rx; s.poly([(x+rx*math.cos(a*math.pi/14), y+ry*math.sin(a*math.pi/14)) for a in range(28)], col, w, fill, True)
    def text(s, t, x, y, size=40, col=INK, align=0, font="Poppins", maxw=None):
        c = s.c; c.select_font_face(font, 0, 1); c.set_font_size(size); e = c.text_extents(t)
        if maxw and e.x_advance > maxw: size *= maxw/e.x_advance; c.set_font_size(size); e = c.text_extents(t)
        c.set_source_rgb(*col); c.move_to(x - e.x_advance*(0.5 if align == 0 else 0 if align < 0 else 1), y); c.show_text(t); c.new_path(); return e.x_advance
    def coin(s, x, y, r=22, t="₹", fill=GOLD): s.oval(x, y, r, fill=fill, w=4); t and s.text(t, x, y + r*.42, r*1.15)
    def note(s, x, y, w=110, h=56, t="₹5,000", fill=(.78, .92, .8)): s.box(x-w/2, y-h/2, w, h, fill, lw=4); s.text(t, x, y+h*.16, h*.42, maxw=w*.86)
    def cross(s, x, y, r=60, col=RED, w=13): s.line(x-r, y-r, x+r, y+r, col, w); s.line(x-r, y+r, x+r, y-r, col, w)
    def bubble(s, x, y, w, h, think=False):
        s.oval(x, y, w/2, h/2)
        if think: s.oval(x-w*.28, y+h*.62, 13); s.oval(x-w*.36, y+h*.82, 7)
    def man(s, x, y, k=1., shirt=BLUE, mood="ok", arms=(35, 35), t=0, legs=True, tie=False, tilt=0):
        """x, y = feet. arms = angles from hanging down, left and right (180 = straight up)."""
        c = s.c; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(math.radians(tilt)); b = 2*math.sin(t*5)
        if legs: s.line(0, -78, -24, 0); s.line(0, -78, 24, 0)
        for a, d in zip(arms, (-1, 1)):
            q = math.radians(a); s.line(d*22, -150+b, d*(22+66*math.sin(q)), -150+b+66*math.cos(q), w=6)
        s.poly([(-25, -160+b), (25, -160+b), (20, -76), (-20, -76)], INK, 5, shirt, True)
        if tie: s.poly([(-6, -158+b), (6, -158+b), (3, -118), (0, -110), (-3, -118)], INK, 2, RED, True)
        s.oval(0, -204+b, 43, fill=WHITE)
        s.poly([(-41, -214+b), (-30, -244+b), (0, -254+b), (30, -244+b), (41, -214+b), (18, -230+b), (-14, -228+b)], INK, 3, INK, True)
        for d in (-1, 1): s.oval(d*15, -204+b, 4 if mood != "shock" else 7, fill=INK, w=1)
        m = -182+b
        if mood == "happy": s.poly([(-16, m-3), (-8, m+6), (8, m+6), (16, m-3)])
        elif mood == "sad": s.poly([(-14, m+8), (0, m-1), (14, m+8)])
        elif mood == "shock": s.oval(0, m+3, 8, 12, fill=INK, w=1)
        elif isinstance(mood, float): s.oval(0, m, 12, 1.5 + 11*mood, fill=RED, w=3)
        else: s.line(-11, m+1, 11, m+1)
        c.restore()
