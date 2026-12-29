"""ULIP reel, script v5: one story, one question, one ending: how to check your own. Each beat: (spoken, caption, picture, pause after in seconds)."""
import math
from draw import *
TR = dict(shirt=BLUE, tie=True)                       # the trader
def label(p, t, y=175): p.text(t, W/2, y, 19, (.42, .42, .42), maxw=500)
def desk(p, t, u):
    p.box(300, 330, 200, 130, (.1, .11, .14)); pts = [(312+i*16, 425-60*abs(math.sin(i*.9+t*1.4))*(i/12+.3)) for i in range(12)]
    p.poly(pts, GREEN, 5); p.box(388, 460, 24, 30, GREY); p.box(250, 490, 270, 16, (.8, .66, .48)); p.line(270, 506, 270, 610); p.line(500, 506, 500, 610)
def b1(p, t, u):
    desk(p, t, u); p.man(130, 610, 1.15, t=t, arms=(30, 95), mood="happy", **TR)
    q = pop((t-.9)/.4)
    if q > 0: p.oval(270, 210, 125*q, 88*q, GOLD); p.text("₹100 crore", 270, 222, 42*q); t > 1.7 and p.text("a client's money", 270, 330-16, 24)
def b2(p, t, u):
    p.man(150, 610, 1.15, t=t, arms=(30, 100), **TR); p.box(300, 400, 170, 200, WHITE); p.text("HIS OWN", 385, 445, 24, GREY); p.text("ULIP", 385, 490, 44, BLUE)
def b3(p, t, u):
    b2(p, 9, 1); p.man(150, 610, 1.15, mood="shock", arms=(30, 100), **TR)
    q = pop((t-.35)/.3); q > 0 and p.text("₹600", 270, 300, 130*q, RED)
    for i in range(6): y = min(585-i*1, 300+(t-.5-i*.1)*900); t > .5+i*.1 and p.coin(315+i*28, y, 14)
def b4(p, t, u):
    p.man(270, 640, 1.35, mood="happy", arms=(140, 140), t=t, **TR); q = pop((t-.5)/.35)
    if q > 0: p.bubble(270, 225, 400*q, 130*q, True); p.text("10%+ a year!", 270, 242, 50*q, GREEN)
def b5(p, t, u):
    h = 330*ease(t/.9); p.man(85, 640, .95, t=t, arms=(30, 80), **TR); p.man(465, 640, .95, shirt=GOLD, arms=(80, 30), t=t)
    p.box(165, 230, 210, h, WHITE); h > 120 and p.text("STATEMENT", 270, 275, 28)
    for i in range(5): h > 110+i*45 and p.line(190, 310+i*45, 350 if i % 2 else 310, 310+i*45, GREY, 6)
def pile(p, n, x=270, y=590):
    for i in range(n): p.box(x-85+6*math.sin(i*2), y-i*15, 170, 13, (.78, .92, .8), lw=2.5)
def b6(p, t, u):
    n = min(20, int(t/(u*.85)*20)+1); pile(p, n); p.text(f"Month {n}", 270, 250, 46, BLUE); p.note(270, 280+((t*7) % 1)*(290-n*15), t="₹5,000")
def b7(p, t, u): pile(p, 20); p.text("₹1,00,000", 270, 255, 84*pop(t/.35)+.1); p.text("paid in", 270, 640, 30, GREY)
def b8(p, t, u):
    pile(p, 20, 190); q = pop((t-.5)/.35); p.text("₹1,00,600", 270, 235, 80, RED); p.man(430, 600, .95, mood="shock" if t > .6 else "ok", arms=(150, 150) if t > .6 else (30, 30), t=t, **TR)
    q > 0 and p.text("only +₹600", 270, 285, 38*q, RED)
def b9(p, t, u):
    p.text("His ULIP", 150, 640, 28); p.text("Bank RD", 385, 640, 28); p.box(100, 565, 100, 34, RED); p.text("₹600", 150, 545, 40, RED)
    h = 323*ease((t-.3)/(u*.75)); p.box(335, 599-h, 100, h, GREEN); h > 40 and p.text(f"₹{int(5700*h/323):,}", 385, 580-h, 48, GREEN); label(p, "RD at 6.5%, before tax")
def b10(p, t, u):
    for k, (n, c) in enumerate((("charges", RED), ("life cover", BLUE))):
        q = ease((t-.4-k*.7)/.5)
        if q > 0: x = -80+q*(150 if not k else 160); x = x if not k else W-x; p.text(n, max(95, min(445, x)), 330+k*110, 32, c); p.line(100 if not k else 440, 350+k*110, 185 if not k else 355, 350+k*110, c, 8)
    cut = 7*ease((t-.7)/1.6); pile(p, int(20-cut)); p.text("early years", 270, 250, 40)
def b11(p, t, u):
    p.man(270, 640, 1.4, mood="sad", arms=(110, 110), t=t, **TR)
    for i, x in enumerate((110, 430, 270)): t > .2+i*.2 and p.text("?", x, 260-(i == 2)*40+8*math.sin(t*6+i), 100, RED)
def b12(p, t, u): p.text("WHY?", 270, 470, 170*pop(t/.25)+.1, RED)
def b13(p, t, u):
    r = 45+75*ease((t-.4)/1.5); p.oval(385, 300, r, fill=GOLD); p.text("₹₹₹", 385, 300+r*.25, r*.75); p.poly([(20, 600), (200, 560), (330, 480), (520, 430)], GREY, 8)
    p.man(120, 585, 1.0, shirt=GREEN, mood="happy", arms=(30, 125), t=t); p.text("some day...", 385, 460, 30)
def b14(p, t, u):
    n = min(10, int(t/(u*.85)*10)+1)
    for i in range(n): p.note(95+(i % 5)*88, 300+(i//5)*105, 78, 52, f"Yr {i+1}")
    p.text("You pay", 270, 235, 40); p.man(270, 640, .95, shirt=GREEN, mood="ok", arms=(40, 40), t=t); label(p, "Example of a fixed-payout plan, not a ULIP")
def b15(p, t, u):
    p.text("₹1 lakh", 270, 290, 110*pop(t/.3)+.1, GREEN); p.text("every month", 270, 335, 36)
    for i in range(9): p.note(50+i*55, 380+((t*260+i*83) % 230), 60, 32, "₹₹")
    if t > .9: p.box(60, 610, 420, 50, GOLD); p.text("feels like ₹56,000 today*", 270, 645, 29)
    label(p, "*In 10 years, at 6% inflation. Fixed-payout plan, not a ULIP")
def b16(p, t, u):
    p.box(110, 300, 320, 230, PAPER, RED, 7); p.text("Earned so far", 270, 360, 38); p.text("?", 270, 490, 120*pop((t-.4)/.3)+.1, RED)
def b17(p, t, u):
    for i in range(7): x = 60+i*62; t/u*8 > i and p.oval(x, 560-(i % 2)*34, 15, 9, INK)
    p.coin(470, 420, 48); p.man(40+330*ease(t/u), 520, .8, shirt=GREEN, arms=(20, 60), t=t)
def cut(p, v, u):
    p.text("Your first-year premium", 270, 255, 32); p.box(45, 300, 450, 170, (.78, .92, .8)); p.box(45, 300, 4.5*v, 170, RED); p.text("₹100", 370, 405, 60)
    p.text(f"₹{v:.0f}", 45+max(2.25*v, 50), 550, 78, RED); p.text("goes as commission", 45, 592, 28, RED, -1); label(p, "IRDAI paper, 23 Sept 2026")
def b18(p, t, u): cut(p, 14*ease((t-u*.45)/.6), u)
def b19(p, t, u): cut(p, 14+19*ease((t-.4)/.6), u); p.text("highest seen, not typical", 270, 650, 26)
def b20(p, t, u):
    p.text("100 policies", 270, 235, 34); gone = int(52*ease((t-.7)/1.5))
    for i in range(100):
        x, y = 63+(i % 10)*46, 285+(i//10)*36; dead = 99-i < gone; p.oval(x, y, 13, fill=RED if dead else GREEN, w=2.5)
    p.text("only 48 still running after 5 years", 270, 655, 25); label(p, "All life policies, not only ULIPs. IRDAI paper, Sept 2026")
def bars(p, a, b):
    for i, h in enumerate((250-130*a, 34, 34+20*b, 34+55*b, 34+90*b)): p.box(60+i*88, 590-h, 64, h, RED if not i else GREEN); p.text(("Yr 1", "2", "6", "9", "12")[i], 92+i*88, 628, 24)
    p.text("Commission", 270, 235, 36); p.box(120, 255, 300, 44, GOLD); p.text("PROPOSAL, not a rule yet", 270, 285, 21)
    label(p, "Sketch of the idea, not to scale")
def b21(p, t, u): bars(p, ease((t-1)/1.1), 0)
def b22(p, t, u): bars(p, 1, ease((t-.2)/1.1))
def sheet(p, n, plus=False, fx=False):
    p.box(50, 215, 440, 58, GREEN); p.text("Excel", 70, 256, 32, WHITE, -1)
    R = [("1 Apr 2025", "-5,000"), ("1 May 2025", "-5,000"), ("...", "..."), ("1 Nov 2026", "-5,000"), ("Today", "+1,00,600"), ("=XIRR( )", "")]
    for i, (a, b) in enumerate(R):
        on = i < n or i == 4 and plus or i == 5 and fx; p.box(50, 273+i*62, 440, 62, GOLD if on and i > 3 else WHITE, GREY, 3)
        if on: p.text(a, 70, 315+i*62, 29, INK, -1); p.text(b, 470, 315+i*62, 31, RED if i < 4 else GREEN, 1)
def b23(p, t, u): p.man(270, 640, 1.3, shirt=GOLD, mood="happy", arms=(40, 150), t=t); q = pop(t/.3); p.bubble(270, 250, 330*q+1, 110*q+1); p.text("Your turn", 270, 266, 48*q+.1)
def b24(p, t, u): sheet(p, min(4, int((t-.6)/.45)+1) if t > .6 else 0)
def b25(p, t, u): sheet(p, 4, t > .5)
def b26(p, t, u): sheet(p, 4, True, t > .5)
def b27(p, t, u): b4(p, 9, u); t > .6 and p.cross(270, 225, 85*pop((t-.6)/.25))
def b28(p, t, u): p.text("0.7%", 270, 340, 165*pop((t-.3)/.35)+.1, RED); p.text("a year", 270, 390, 38); p.man(270, 640, .95, mood="sad", arms=(15, 15), t=t, **TR)
def b29(p, t, u): p.text("YOURS?", 270, 345, 112*pop((t-.25)/.3)+.1, BLUE); p.man(270, 640, 1.05, shirt=GOLD, mood="ok", arms=(35, 92), t=t)
def c3(p, t, u):
    pile(p, 20); p.text("+₹600", 270, 240, 80, RED); p.text("₹1 lakh put in", 270, 640, 30); q = pop((t-u*.45)/.3); q > 0 and p.text("20 months", 445, 440, 32*q, BLUE, maxw=150)
def c4(p, t, u):
    p.text("His ULIP", 150, 640, 28); p.text("Bank FDs", 385, 640, 28); p.box(100, 565, 100, 34, RED); p.text("₹600", 150, 545, 40, RED)
    h = 323*ease((t-.3)/(u*.75)); p.box(335, 599-h, 100, h, GREEN); h > 40 and p.text(f"₹{int(5700*h/323):,}", 385, 580-h, 48, GREEN); label(p, "₹5,000 into an FD each month at 6.5%, before tax")
def c7(p, t, u): b11(p, t, u)
def c11(p, t, u):
    for i, h in enumerate((270, 60, 60, 60, 60)): q = ease((t-.3-i*.12)/.4); p.box(60+i*88, 590-h*q, 64, h*q+1, RED if not i else GREY); p.text(f"Yr {i+1}", 92+i*88, 628, 24)
    p.text("Commission is biggest in year 1", 270, 250, 29); label(p, "Sketch of the idea, not to scale")
def c13(p, t, u):
    for i, h in enumerate((270, 210, 155, 105, 70)): q = ease((t-.1-i*.1)/.35); p.box(60+i*88, 590-h*q, 64, h*q+1, RED); p.text(f"Yr {i+1}", 92+i*88, 628, 24)
    p.text("Charges", 270, 250, 38, RED); x = 40+330*ease((t-.7)/1.2); p.man(x+70, 585, .75, shirt=GREEN, mood="sad", arms=(30, 60), t=t); label(p, "Usual pattern, not to scale")
def c15(p, t, u):
    p.man(120, 640, 1.05, mood="ok", arms=(30, 120), t=t, **TR); p.box(215, 280, 270, 190, WHITE, RED, 7); p.text("Real return", 350, 335, 34); p.text("?", 350, 445, 110*pop((t-.3)/.3)+.1, RED)
def c19(p, t, u):
    p.box(110, 225, 320, 190, WHITE, GREEN, 8); p.text("Your real return", 270, 280, 34); p.text("= ?%", 270, 375, 90*pop((t-.4)/.35)+.1, GREEN); p.man(270, 660, 1.0, shirt=GOLD, mood="happy", arms=(150, 150), t=t)
def d3(p, t, u):
    b3(p, t, u)
    if t > 1.0: p.box(80, 165, 380, 46, GOLD); p.text("on ₹1 lakh, in 20 months", 270, 197, 27)
def d13(p, t, u):
    for i, h in enumerate((270, 225, 180, 140, 105, 40, 32)): q = ease((t-.05-i*.06)/.3); p.box(28+i*70, 590-h*q, 52, h*q+1, RED if i < 5 else GREEN); p.text(f"Yr {i+1}", 54+i*70, 628, 20)
    p.text("Charges", 270, 235, 38, RED); x = 60+255*ease(t/1.0); p.man(x, 318+min(1, t)*150, .6, shirt=BLUE, mood="sad", arms=(30, 60), t=t)
    if t > 1.0: q = pop((t-1.0)/.3); p.text("leaves here", 330, 300, 30*q+.1, BLUE); p.line(348, 590, 348, 480, BLUE, 5)
    label(p, "Usual pattern, not to scale")
def d21(p, t, u):
    bars(p, ease((t-1.2)/1), 0); q = ease((t-.9)/.4); p.line(45, 468, 45+110*q, 468, INK, 7); q > .9 and p.text("LIMIT", 205, 478, 28, INK)
def d14(p, t, u):
    p.box(130, 230, 280, 360, WHITE, INK, 6); p.box(130, 230, 280, 80, GREEN, INK, 6); p.text("PAYOUT PLAN", 270, 282, 32, WHITE); p.text("₹₹₹", 270, 430, 70*pop(t/.3)+.1, GREEN); p.text("every month!", 270, 490, 28); label(p, "Example of a fixed-payout plan, not a ULIP")
def d25a(p, t, u):
    p.box(165, 225, 210, 390, WHITE, INK, 9); p.text("Insurer's app", 270, 275, 24, GREY); p.text("Fund value", 270, 350, 27); q = pop((t-.1)/.3); p.box(182, 375, 176, 70, GOLD); p.text("₹1,00,600", 270, 422, 34*q+.1, maxw=160); p.text("units × today's NAV", 270, 485, 17, GREY, maxw=180); p.box(200, 530, 140, 44, BLUE, INK, 3); p.text("Statement", 270, 559, 20, WHITE)
BEATS = [
 ("A trader manages a hundred crore for one client.", "A trader manages *₹100 crore*", b1, .3, "HOOK"),
 ("His own ulip", "His own *ULIP*", b2, .02, "HOOK"), ("made him six hundred rupees.", "made him *₹600*", d3, .4, "HOOK"),
 ("The same money in bank FDs would have made about five thousand seven hundred.", "In bank FDs: about *₹5,700*", c4, .4, "THE GAP"),
 ("But he thought it was earning double digits.", "But he thought: *double digits*", b4, .3, "THE GAP"),
 ("So how did he miss it?", "So how did he *miss* it?", b11, .4, "THE QUESTION"),
 ("Because policies are often sold on a big future number.", "Sold on a big *future* number", b13, .3, "REASON 1"),
 ("Like payout plans.", "Like *payout plans*", d14, .4, "REASON 1"),
 ("Pay for ten years,", "“Pay for *10 years*...", b14, .15, "REASON 1"), ("then get one lakh a month.", "...get *₹1 lakh* a month”", b15, .35, "REASON 1"),
 ("Not on what you have earned so far.", "Not on what you *earned so far*", b16, .45, "REASON 1"),
 ("Why?", "*Why?*", b12, .4, "REASON 2"), ("Follow the incentive.", "Follow the *incentive*", b17, .4, "REASON 2"),
 ("First-year commission on ulips averages fourteen percent of the premium.", "ULIP commission: *14%* average", b18, .25, "REASON 2"),
 ("It can go up to thirty-three.", "It can go up to *33%*", b19, .35, "REASON 2"),
 ("So the biggest payout comes in year one.", "Biggest payout: *year one*", c11, .4, "REASON 2"),
 ("But more than half of life policies stop before year five.", "*More than half* stop before year 5", b20, .25, "THE COST"),
 ("Just when charges usually start coming down.", "just when charges *come down*", d13, .45, "THE COST"),
 ("So the regulator has proposed a limit on first-year commission,", "Proposed: a *limit* on year one", d21, .15, "THE FIX"), ("and higher pay in later years, if the policy lasts.", "*more later*, if the policy lasts", b22, .5, "THE FIX"),
 ("So, how do you check yours?", "How do you check *yours*?", b29, .4, "CHECK YOURS"),
 ("Put every premium in Excel as a minus, with its date.", "Every premium as *minus*, with date", b24, .3, "CHECK YOURS"),
 ("Then today's fund value, from your insurer's app,", "Fund value from your *insurer's app*", d25a, .1, "CHECK YOURS"), ("as a plus.", "as a *plus*", b25, .35, "CHECK YOURS"), ("Then use the XIRR function.", "Use the *XIRR* function", b26, .5, "CHECK YOURS"),
 ("That is what you have really earned.", "That is what you *really earned*", c19, 1.0, "LAST LINE")]
