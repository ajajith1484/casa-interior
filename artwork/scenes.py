"""python scenes.py OUT_DIR [--draft] [scene ...]   needs: pip install bpy"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

def shell(S, w=9, d=8, h=3.6, left=None, back=None, right=None, lw='sand', bw='burgundy', rw='sand', lo=(), bo=(), ro=(), floor='floor', ceil='ceiling'):
    box(0, d/2, -.1, w+14, d+16, .2, S[floor], 0); box(0, d/2, h+.1, w+.6, d+6, .2, S[ceil], 0)
    wall(-3, d+.3, h, -w/2-.3, .3, S[lw], lo, 'x'); wall(-w/2-.3, w/2+.3, h, d, .3, S[bw], bo); wall(-3, d+.3, h, w/2, .3, S[rw], ro, 'x')
    wall(-w/2-.3, w/2+.3, h, -3.3, .3, S['sand'])

def beyond(S, w, d, m='olive', h=3.4):
    """A second room behind the back wall, so arches lead somewhere."""
    wall(-w/2-.3, w/2+.3, h, d+4, .2, S[m]); wall(d+.3, d+4, h, w/2, .2, S[m], (), 'x'); wall(d+.3, d+4, h, -w/2-.2, .2, S['sand'], [(d+2, 2.2, 2.7, 'rect', 0)], 'x')

def frames(S, xs, at, h, top=.0):
    for y in xs: box(at, y, h/2, .05, .05, h, S['black'], 0)

def outdoors(S): world(k=1.6); hills(S); area((1.5, -2.8, 3.0), (0, 5, 1), 4, 1.5, 130, (1,.80,.62))

def tree(S, x, y, h=3, seed=1, n=16): branches(x, y, 0, h, S['leaf'], S['twig'], n, .6, .11, seed, 90)

# ---- scenes: each returns (width, height, exposure[, bw]) --------------------------------
def panel(S, x, y, z, w, h, m):
    """Framed joinery panel facing the camera: a double moulding around a raised field."""
    for g, b, t in ((0, .045, .034), (.055, .022, .020)):
        W, H = w-2*g, h-2*g
        for s in (-1, 1): box(x+s*(W-b)/2, y-t/2, z, b, t, H, m, .012, seg=4); box(x, y-t/2-.0005, z+s*(H-b)/2, W, t, b, m, .012, seg=4)
    if min(w, h) > .3: box(x, y-.007, z, w-.23, .016, h-.23, m, .008, seg=3)
def door(S, hx, w, h, ang, side, m):
    import bpy
    before = set(bpy.data.objects); x = side*w/2
    box(x, 0, h/2+.02, w, .06, h, m, .006)
    for z, ph in ((h*.76, h*.40), (h*.47, h*.13), (h*.215, h*.33)): panel(S, x, -.03, z, w*.70, ph, m)
    k = side*(w-.09); box(k, -.04, h*.46, .06, .02, .34, S['brass'], .012, seg=4); tube([(k,-.05,h*.47), (k,-.10,h*.47), (k-side*.13,-.10,h*.465)], .012, S['brass']); ball(k, -.055, h*.525, .024, S['brass']); ball(k, -.055, h*.395, .024, S['brass'])
    e = bpy.data.objects.new('hinge', None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}: o.parent = e
    e.location = (hx, 0, 0); e.rotation_euler = (0, 0, ang)

def hero(S):
    m = mat('lacquer', (.105,.0045,.008), .38, kind='wood', scale=1.3); world((.02,.02,.03), (.05,.03,.03), .25)
    H = 3.05; box(0, 0, -.05, 14, 12, .1, S['redrug'], 0); box(0, -.10, .012, 14, .10, .024, S['brass'], .004)
    for s in (-1, 1):
        box(s*(1.02+2.5), .10, 2, 5, .12, 4.2, m, 0); box(s*1.07, .02, H/2, .12, .16, H+.1, m, .02, seg=4)
        for i, (c, w) in enumerate(((1.66, .72), (2.28, .28), (2.95, .80), (3.7, .4))): panel(S, s*c, .04, 1.98, w, 2.3, m); panel(S, s*c, .04, .43, w, .5, m)
        box(s*3.5, .02, .76, 4.8, .07, .07, m, .02, seg=4); box(s*3.5, .02, .09, 4.8, .06, .16, m, .02)
        door(S, s*1.0, .98, H, s*radians(38), -s, m)
    box(0, .1, H+.65, 2.4, .12, 1.2, m, 0); box(0, 6, 2, 9, .1, 5, S['ink'], 0)
    area((-3.2, -3.4, 3.6), (.2, 0, 1.5), .9, .9, 170, (1,.66,.46)); area((3.6, -2.6, 2.6), (1.2, 0, 1.4), .5, .5, 45, (1,.5,.36)); area((0, 2.6, 2.6), (0, .8, 0), .8, .8, 30, (1,.25,.16))
    camera((0, -4.9, 1.38), (0, 0, 1.30), 27); return 1900, 1180, -.05

def still_living(S):
    outdoors(S); shell(S, 9, 8, 3.8, lo=[(4.4, 5.6, 3.5, 'rect', 0)], bw='sand', rw='burgundy', bo=[(3.2, 1.5, 2.9, 'rect', 0)]); beyond(S, 9, 8, 'wine')
    for x, w in ((-2.6, 1.3), (-.4, 2.6)): box(x, 7.8-.3*(w > 2), 1.9, w, .5, 3.8, S['burgundy'], .01)
    frames(S, (1.7, 4.4, 7.1), -4.6, 3.5); sofa_arc(.6, 4.2, 2.35, 25, 150, 6, S['velvet']); armchair(-3.0, 2.6, S['velvet'], -1.2, 1.25)
    box(.1, 3.7, .33, 2.1, 1.0, .14, S['stone'], .02); box(-.5, 3.7, .13, .5, .7, .26, S['stone'], .02); box(.7, 3.7, .13, .5, .7, .26, S['stone'], .02)
    stack(-.3, 3.7, .40, S, 2, 1); vase(.55, 3.75, .40, .7, S['black']); box(.3, 3.9, .008, 5, 3.8, .016, S['rug'], 0)
    mushroom(-3.5, 6.5, 0, 1.55, S['brass'], S, .22); tree(S, -7, 5.5, 3.6); sun(196, 24, 12); camera((.3, -2.2, 1.35), (-.1, 6, 1.35), 25); return 1600, 1000, .1

def kitchen(S, front, wallm, stoolm, islandm, shape='rect'):
    outdoors(S); shell(S, 7, 7, 3.4, lo=[(3.4, 4.6, 3.1, 'rect', 0)], bw=wallm, rw=wallm)
    box(.3, 6.7, .45, 6.2, .62, .9, S[front], .004); box(.3, 6.7, .93, 6.2, .66, .05, S[islandm], .006); box(.3, 6.96, 1.3, 6.2, .05, .7, S[islandm], .004)
    box(.3, 6.8, 2.5, 6.2, .42, 1.6, S[front], .004); box(.3, 6.72, 1.68, 5.8, .03, .02, S['glow'], 0)
    for i in range(9): box(-2.5+i*.7, 6.38, .46, .006, .01, .84, S['ink'], 0); box(-2.5+i*.7, 6.585, 2.5, .006, .01, 1.58, S['ink'], 0)
    box(.5, 4.2, .45, 2.9, .95, .9, S[islandm], .01); box(.5, 4.2, .93, 3.2, 1.15, .07, S[islandm], .012)
    for i in range(3): stool(-.4+i*.85, 3.35, S[stoolm], S, .70)
    if shape == 'rect': box(.5, 4.2, 2.25, 2.3, .05, .05, S['brass'], .01); box(.5, 4.2, 2.22, 2.2, .03, .012, S['glow'], 0); [tube([(x, 4.2, 2.27), (x, 4.2, 3.4)], .005, S['brass']) for x in (-.4, 1.4)]; area((.5, 4.2, 2.18), (.5, 4.2, 0), 2.1, .05, 22, (1,.6,.3))
    else: [pendant(x, 4.2, 2.05, 3.4, .38, S['ivory'], S) for x in (-.3, 1.3)]
    h = vase(1.3, 4.2, .97, .8, S['black']); branches(1.3, 4.2, .97+h, .75, S['leaf'], S['twig'], 9, .6, .05, 4); vase(-1.9, 6.65, .96, .5, S['sand'], 1); books(1.9, 6.75, .955, .4, S, 3); lathe([(.05,0),(.16,.05),(.19,.08)], S['walnut'], (-.2, 4.25, .965), thick=.01)
    tree(S, -6.5, 4.5, 3.2, 5); sun(200, 22, 10); camera((-1.1, -.6, 1.4), (.55, 5, 1.2), 26); return 1600, 1000, .2
def still_kitchen(S): return kitchen(S, 'burgundy', 'wine', 'velvet', 'stone')
def forma_kitchen(S): return kitchen(S, 'oak', 'olive', 'linen', 'stone', 'dome')
def ombra_kitchen(S):
    r = kitchen(S, 'walnut', 'burgundy', 'velvet', 'redstone'); camera((2.2, -.9, 1.5), (.1, 5, 1.15), 25); return r

def dining(S, wallm, chairm, tm, arch=True, night=False):
    world(k=.25 if night else .9); hills(S); shell(S, 9, 7, 3.7, lo=[(1.6, 1.8, 3.1, 'arch', 0), (4.4, 1.8, 3.1, 'arch', 0)], bw=wallm, rw=wallm, bo=[(-1.7, 1.9, 2.9, 'arch', 0), (1.6, 1.9, 2.9, 'arch', 0)] if arch else []); beyond(S, 9, 7, 'olive' if wallm != 'olive' else 'sand')
    cyl(0, 3.6, .70, 1.15, .07, S[tm], .02); cyl(0, 3.6, 0, .42, .71, S[tm], .02)
    for i in range(6): a = i*pi/3+.4; chair(1.45*cos(a), 3.6+1.45*sin(a), S[chairm], S, a-pi/2)
    for i in range(6): a = i*pi/3+.4; cyl(.8*cos(a), 3.6+.8*sin(a), .772, .13, .012, S['black']); lathe([(.03,0),(.006,.01),(.006,.09),(.035,.14),(.032,.19)], S['brass'], (.8*cos(a+.25), 3.6+.8*sin(a+.25), .772), thick=.002)
    h = vase(0, 3.6, .77, .9, S['sand'], 1); branches(0, 3.6, .77+h*.9, .95, S['leaf'], S['twig'], 11, .55, .055, 6)
    pendant(-.0, 3.6, 2.25, 3.7, .48, S['wine'] if wallm != 'burgundy' else S['brass'], S)
    for x in (-3.3, -.05, 3.2): ball(x, 6.9, 2.0, .10, S['globe']); lamp(x, 6.72, 2.0, 9)
    vase(3.6, 5.9, 0, 2.0, S['clay'] if 'clay' in S else S['terracotta'], 1); branches(3.6, 5.9, .95, 1.5, S['leaf'], S['twig'], 12, .5, .07, 8, 40); tree(S, -6.6, 3, 3.3, 2)
    lamp(-1.7, 9, 2.4, 60, .2); lamp(1.6, 9, 2.4, 40, .2)
    if not night: sun(200, 24, 10)
    camera((-.6, -1.9, 1.45), (.1, 4.5, 1.25), 27); return 1600, 1000, .35
def still_dining(S): return dining(S, 'sand', 'velvet', 'redstone')
def line_dining(S): return dining(S, 'burgundy', 'velvet', 'stone', night=True)[:2]+(.7,)
def forma_dining(S): return dining(S, 'olive', 'linen', 'oak')

def bath(S, wallm, tubm='stone', towel='velvet'):
    outdoors(S); shell(S, 6, 6, 3.3, lo=[(3.3, 3.4, 3.0, 'rect', .0)], bw=wallm, rw='sand', bo=[(1.5, 1.7, 2.8, 'arch', 0)]); beyond(S, 6, 6, 'sand')
    P = [(.30,0),(.52,.03),(.66,.20),(.73,.42),(.78,.60),(.80,.62),(.77,.63),(.72,.58),(.64,.32),(.50,.16),(.0005,.13)]
    lathe(P, S[tubm], (-1.0, 3.6, 0), 96, 1.25, .72); tube([(-2.35,4.1,0),(-2.35,4.1,.95),(-2.3,4.05,1.03),(-2.1,3.95,1.03),(-1.98,3.9,.97)], .014, S['brass'])
    box(2.75, 3.4, .72, .55, 2.4, .32, S['redstone' if wallm != 'olive' else 'oak'], .008); lathe([(.12,0),(.2,.08),(.22,.13),(.2,.13),(.16,.05)], S['stone'], (2.72, 3.4, .88)); box(2.98, 3.4, 1.75, .02, 1.9, 1.2, mat('mirror', (.8,.75,.7), .03, 1), .004)
    for y in (2.3, 4.5): ball(2.9, y, 1.8, .08, S['globe']); lamp(2.75, y, 1.8, 7)
    cyl(.35, 2.7, 0, .19, .45, S['walnut'], .01); h = vase(.35, 2.7, .45, .7, S['black']); branches(.35, 2.7, .45+h, .6, S['redleaf'], S['twig'], 8, .5, .04, 9)
    puff(-.55, 3.02, .47, .42, .07, .46, S[towel], .05, .3); box(-.8, 2.5, .01, 2.2, 1.0, .02, S['rug'], 0); curtain(-2.86, 4.9, -2.86, 5.8, 3.2, S['linen'], 5); lamp(1.5, 8, 2.4, 40, .2); tree(S, -5.5, 3.6, 3, 7)
    sun(200, 22, 11); camera((1.3, -1.3, 1.4), (-.35, 4.2, .95), 26); return 1600, 1000, .2
def still_bath(S): return bath(S, 'sand')
def ombra_bath(S): return bath(S, 'burgundy')
def forma_bath(S): return bath(S, 'olive', 'stone', 'linen')

def bedroom(S, wallm, bedm, throw):
    outdoors(S); shell(S, 8, 6.5, 3.4, lo=[(3, 4.2, 3.1, 'rect', 0)], bw=wallm, rw='sand')
    puff(.4, 6.15, .75, 3.6, .30, 1.25, S[bedm], 0, .4); puff(.4, 4.9, .22, 2.3, 2.3, .36, S[bedm], 0, .2); puff(.4, 4.85, .50, 2.2, 2.25, .30, S['linen'], 0, .35); puff(.4, 4.25, .60, 2.36, .95, .20, S[throw], 0, .45)
    for x in (-.15, .95): q = puff(x, 5.7, .80, .82, .22, .52, S['linen'], 0, .47); q.rotation_euler[0] = -.35; q = puff(x*.8+.1, 5.45, .74, .52, .18, .38, S[throw], .1, .48); q.rotation_euler[0] = -.4
    for s in (-1.45, 2.25): cyl(s, 5.9, 0, .27, .48, S['stone'], .02); mushroom(s, 5.9, .48, .42, S['brass'], S, .15)
    art(.4, 6.47, 2.35, 1.3, 1.1, S, base='ivory', shape='terracotta' if wallm == 'burgundy' else 'wine'); box(.2, 3.9, .01, 5, 3.6, .02, S['rug'], 0); armchair(-2.5, 3.4, S['boucle'], -2.0, 1.1); curtain(-3.85, .5, -3.85, 1.5, 3.3, S['linen'], 6); curtain(-3.85, 4.5, -3.85, 5.5, 3.3, S['linen'], 6)
    tree(S, -6.5, 3, 3.2, 3); sun(203, 22, 10); camera((-1.2, -1.8, 1.45), (.3, 5, 1.0), 27); return 1600, 1000, .2
def still_bedroom(S): return bedroom(S, 'burgundy', 'velvet', 'velvet')
def sable_bedroom(S): return bedroom(S, 'olive', 'green', 'velvet')
def ombra_bedroom(S): return bedroom(S, 'wine', 'boucle', 'velvet')

def arches_living(S, wallm, sofam, cush, rug, inner):
    outdoors(S); shell(S, 9, 7.5, 4.0, lo=[(2, 2.1, 3.6, 'rect', 0), (5, 2.1, 3.6, 'rect', 0)], bw=wallm, rw=wallm, bo=[(-2.4, 2.6, 3.1, 'arch', 0), (1.2, .95, 2.5, 'arch', 0)]); beyond(S, 9, 7.5, inner, 3.8)
    box(1.2, 7.72, 1.25, .95, .04, 2.6, S[inner], 0)
    for i, z in enumerate((.6, 1.05, 1.5)): box(1.2, 7.62, z, .94, .22, .03, S['oak'], .004); books(.85, 7.63, z+.016, .28, S, i); vase(1.42, 7.62, z+.016, .42, [S['black'], S['terracotta'], S['ivory']][i], i)
    sofa_arc(.9, 4.0, 2.3, 10, 165, 7, S[sofam], cushions=S[cush]); table_round(.8, 3.7, .85, .40, S['stone']); h = vase(.65, 3.8, .40, .85, S['black']); branches(.65, 3.8, .40+h, .75, S['leaf'], S['twig'], 10, .7, .05, 12); stack(1.15, 3.5, .40, S, 3, 2, .28)
    box(.8, 3.9, .01, 5.4, 4.2, .02, S[rug], 0); armchair(-2.6, 2.5, S['velvet' if sofam != 'velvet' else 'boucle'], -1.1, 1.2); art(3.1, 7.47, 2.1, 1.2, 1.5, S, shape='olive' if wallm != 'olive' else 'clayp')
    curtain(-4.32, 3.15, -4.32, 3.85, 3.8, S['linen'], 5); curtain(-4.32, 6.1, -4.32, 7.2, 3.8, S['linen'], 7); mushroom(3.7, 5.6, 0, 1.6, S['brass'], S, .28)
    vase(-4.0, 1.0, 0, 1.9, S['terracotta'], 1); branches(-4.0, 1.0, .9, 1.3, S['leaf'], S['twig'], 12, .5, .06, 5, 40)
    cyl(-2.4, 9.6, .7, .8, .06, S['oak']); cyl(-2.4, 9.6, 0, .2, .7, S['oak']); [chair(-2.4+1.1*cos(a), 9.6+1.1*sin(a), S['linen'], S, a-pi/2) for a in (0, 1.6, 3.1, 4.7)]; pendant(-2.4, 9.6, 2.1, 3.8, .35, S['ivory'], S); lamp(-1, 9.5, 2.6, 60, .3)
    tree(S, -7, 3.4, 3.8, 1, 20); sun(202, 26, 11); return 1600, 1000, .2
def forma_living(S): r = arches_living(S, 'olive', 'boucle', 'green', 'rug', 'sand'); camera((-.6, -2.2, 1.45), (.2, 5.5, 1.5), 25); return r
def forma_tall(S): arches_living(S, 'olive', 'boucle', 'green', 'rug', 'sand'); [(ball(x, y, z, r, S['ivory']), tube([(x, y, z+r*.9), (x, y, 4.0)], .006, S['black'])) for x, y, z, r in ((-.4, 4.6, 3.1, .42), (.9, 5, 3.4, .33), (1.9, 4.4, 2.95, .28))]; camera((.8, -1.4, 1.45), (.8, 5.5, 1.75), 27); return 1050, 1400, .25
def sable_living(S): r = arches_living(S, 'burgundy', 'green', 'velvet', 'redrug', 'olive'); camera((-.6, -2.2, 1.45), (.2, 5.5, 1.5), 25); return r[:2]+(.4,)
def featured(S):
    r = arches_living(S, 'wine', 'boucle', 'velvet', 'rug', 'sand'); camera((1.9, -.2, 1.1), (-.3, 5.5, 1.35), 27); return 1700, 1060, .3

def hall(S, a, b):
    outdoors(S); box(0, 8, -.1, 14, 26, .2, S['floor'], 0); box(0, 8, 3.7, 4, 26, .2, S['ivory'], 0)
    wall(-4, 18, 3.6, -1.6, .3, S[a], [(y, 1.2, 2.8, 'arch', 0) for y in (1.6, 5.1, 8.6, 12)], 'x'); wall(-4, 18, 3.6, 1.3, .3, S[b], (), 'x')
    for i, y in enumerate((3.3, 6.8, 10.3)): wall(-1.4, 1.4, 3.6, y, .35, S[[b, a, b][i]], [(0, 1.7, 2.9, 'arch', 0)])
    wall(-3, 3, 3.6, 16, .2, S['sand'], [(0, 1.5, 2.6, 'rect', .0)]); hills(S)
    box(1.05, 1.9, .42, .40, 1.4, .07, S['stone'], .01); box(1.05, 1.5, .2, .34, .12, .4, S['stone'], .01); box(1.05, 2.3, .2, .34, .12, .4, S['stone'], .01); h = vase(1.05, 1.6, .455, .7, S['black']); branches(1.05, 1.6, .455+h, .6, S['leaf'], S['twig'], 8, .4, .045, 3)
    for y in (2.6, 5.1, 8.6): ball(1.22, y, 2.0, .09, S['globe']); lamp(1.1, y, 2.0, 7)
    art(1.27, 1.9, 1.75, .8, 1.0, S, axis='x', shape='wine'); tree(S, -4, 4, 3.3, 3); tree(S, -4.4, 9, 3.3, 4); sun(195, 27, 13); camera((-.25, -2.6, 1.45), (.05, 8, 1.4), 28); return 1600, 1000, .3
def sable_hall(S): return hall(S, 'burgundy', 'olive')
def line_hall(S): return hall(S, 'wine', 'burgundy')
def forma_hall(S): r = hall(S, 'sand', 'olive'); return r

def bar(S, tall=False):
    world(k=.22); hills(S); shell(S, 9, 7, 3.7, lo=[(2.4, 2.0, 3.1, 'arch', 0), (5.2, 2.0, 3.1, 'arch', 0)], bw='wine', rw='burgundy', bo=[(2.7, 2.0, 3.0, 'arch', 0)]); beyond(S, 9, 7, 'olive')
    box(-1.3, 5.2, .55, 4.4, .6, 1.1, S['walnut'], .01); box(-1.3, 5.2, 1.13, 4.7, .85, .07, S['redstone'], .015); box(-1.3, 4.87, 1.075, 4.4, .02, .02, S['glow'], 0)
    for i in range(44): box(-3.45+i*.1, 4.89, .54, .05, .03, 1.0, S['walnut'], .008)
    for i in range(5): stool(-3.0+i*.85, 4.35, S['velvet'], S, .80)
    R = random.Random(4); bm = [mat('b1', (.12,.035,.01), .08), mat('b2', (.03,.04,.015), .08), mat('b3', (.35,.2,.08), .08), S['black']]
    for z in (1.35, 1.85, 2.35, 2.85):
        box(-1.3, 6.75, z, 4.2, .3, .035, S['walnut'], .004); box(-1.3, 6.9, z+.03, 4.1, .02, .015, S['glow'], 0); x = -3.3
        while x < .7: s = R.uniform(.75, 1.1); lathe([(.035*s,0),(.038*s,.01),(.038*s,.17*s),(.014*s,.23*s),(.013*s,.30*s),(.0005,.30*s)], R.choice(bm), (x, 6.72, z+.018), 20); x += R.uniform(.09, .2)
    for i in range(3): pendant(-2.8+i*1.5, 5.2, 2.15, 3.7, .24, S['brass'], S)
    cyl(1.9, 2.5, .68, .62, .06, S['stone'], .02); cyl(1.9, 2.5, 0, .16, .7, S['black']); mushroom(1.9, 2.5, .74, .30, S['brass'], S, .11); [armchair(1.9+1.15*cos(a), 2.5+1.15*sin(a), S['velvet' if a < 3 else 'green'], a-pi/2, 1) for a in (.3, 1.9, 3.4)]
    vase(3.7, 5.6, 0, 2.1, S['terracotta'], 1); branches(3.7, 5.6, 1.0, 1.5, S['leaf'], S['twig'], 14, .5, .07, 8, 45); lamp(2.7, 9, 2.4, 70, .3); ball(4.35, 3.6, 2.1, .11, S['globe']); lamp(4.1, 3.6, 2.1, 16); lamp(1, 0, 3.2, 40, .5)
    if tall: camera((2.6, -1.5, 1.4), (.5, 5.5, 1.6), 28); return 1050, 1400, .9
    camera((1.7, -1.9, 1.45), (-.2, 5.5, 1.35), 25); return 1600, 1000, .85
def line_bar(S): return bar(S)
def line_tall(S): return bar(S, True)
def line_lounge(S): r = bar(S); camera((3.9, .2, 1.25), (.9, 3.8, .85), 30); return r

def shelf_study(S, wallm='wine', view=0):
    outdoors(S); shell(S, 7, 6, 3.4, lo=[(2.7, 3.2, 3.0, 'rect', .5)], bw=wallm, rw=wallm)
    for i in range(5): box(1.3, 5.78, .55+i*.55, 3.6, .36, .035, S['walnut'], .004); box(1.3, 5.92, .58+i*.55, 3.5, .015, .015, S['glow'], 0)
    for x in (-.5, .7, 1.9, 3.1): box(x, 5.78, 1.65, .035, .36, 2.8, S['walnut'], .004)
    for i in range(5):
        for j in range(3): (books(-.44+j*1.2, 5.74, .57+i*.55, .5+.1*((i+j) % 3), S, i*3+j, .30) if (i+j) % 3 else vase(.0+j*1.2, 5.74, .57+i*.55, .6, [S['ivory'], S['black'], S['terracotta']][j], (i+j) % 3))
    box(-.2, 2.9, .74, 2.9, 1.25, .06, S['redstone'], .012); [box(x, 2.9, .36, .12, 1.0, .72, S['walnut'], .01) for x in (-1.4, 1.0)]
    R = random.Random(2)
    for i in range(9): box(-1.2+R.random()*2.0, 2.5+R.random()*.8, .775+i*.0015, .42, .30, .0014, S['paper'], 0, R.uniform(-.6, .6))
    for i in range(9): box(.35+(i % 3)*.21, 2.45+(i//3)*.19, .795, .17, .15, .02, [S['burgundy'], S['stone'], S['oak'], S['olive'], S['terracotta'], S['redstone'], S['brass'], S['linen'], S['walnut']][i], .003, .06*(i-4))
    tube([(-.9, 2.5, .79), (-.72, 2.62, .79)], .004, S['black']); tube([(-.3, 2.42, .79), (-.12, 2.40, .79)], .004, S['brass']); mushroom(-1.25, 3.25, .77, .42, S['velvet'], S, .17); vase(1.0, 3.3, .77, .8, S['black']); branches(1.0, 3.3, 1.0, .6, S['leaf'], S['twig'], 9, .6, .045, 2)
    armchair(0, 4.3, S['boucle'], 0, 1.1); box(-2.1, 5.96, 1.75, 1.7, .04, 1.5, S['clayp'], .01)
    for i in range(11): box(-2.75+(i % 4)*.42, 5.93, 1.3+(i//4)*.43, .30, .006, .34 if i % 3 else .24, [S['paper'], S['sand'], S['burgundy'], S['olive']][i % 4], 0)
    tree(S, -5.2, 2.6, 3.2, 6); sun(205, 25, 10)
    camera(*[((-.7, -1.2, 1.55), (.1, 4.4, 1.15), 27), ((1.9, .9, 1.75), (-.5, 3.3, .75), 32), ((.1, 1.75, 1.75), (.25, 2.85, .77), 34)][view]); return 1400, 1270, .35
def study_wide(S): return shelf_study(S, 'burgundy', 0)
def study_desk(S): return shelf_study(S, 'wine', 1)
def study_samples(S): return shelf_study(S, 'wine', 2)
def studio_contact(S): shelf_study(S, 'burgundy', 0); pendant(-.2, 2.9, 1.95, 3.4, .52, S['velvet'], S); camera((-1.2, -.7, 1.5), (.0, 3.6, 1.25), 30); return 1100, 1330, -.1

def atrium(S):
    outdoors(S); shell(S, 9, 8, 4.4, lo=[(y, 1.3, 4.0, 'rect', 0) for y in (1.4, 3.6, 5.8)], bw='terracotta', rw='terracotta', bo=[(-2.7, 1.7, 3.6, 'rect', 0)]); beyond(S, 9, 8, 'sand', 4.2)
    for i in range(15):
        a = radians(200-i*11); r = 2.1; q = box(2.6+r*cos(a), 5.6+r*sin(a)*.8, .12+i*.24, 1.3, .42, .12, S['sand'], .01, a)
    P = [(2.6+2.75*cos(radians(205-i*4)), 5.6+2.75*sin(radians(205-i*4))*.8, i*.0585*1.5+.5) for i in range(45)]
    v = [p for q in P for p in (q, (q[0], q[1], q[2]+.95))]; me = bpy.data.meshes.new('rail'); me.from_pydata(v, [], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(44)]); o = obj(me, 'rail', S['terracotta']); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .10
    box(-2.3, 3.6, .42, 1.9, .55, .12, S['stone'], .015); [box(x, 3.6, .18, .28, .48, .36, S['stone'], .015) for x in (-3.0, -1.6)]; vase(-3.7, 5.6, 0, 1.6, S['walnut'], 1); branches(-3.7, 5.6, .75, 1.7, S['leaf'], S['twig'], 14, .5, .07, 8, 45); tree(S, -6.4, 3, 3.8, 8, 20)
    sun(198, 28, 13); camera((.4, -2.2, 1.4), (-.1, 6, 1.55), 27); return 1500, 1050, .25

def view_room(S):
    outdoors(S); shell(S, 9, 7, 3.6, lw='burgundy', rw='burgundy', bw='sand', bo=[(-1.9, 4.2, 3.2, 'rect', 0), (2.6, 1.7, 2.9, 'arch', 0)]); [box(x, 7.1, 1.6, .05, .05, 3.2, S['black'], 0) for x in (-4, -1.9, .2)]
    for i, (y, h) in enumerate(((60, 5), (100, 9), (150, 17))): prism([(-140, -6)]+[(-140+5*k, h*(.5+.3*sin(k*.23+i*2)+.15*sin(k*.6))) for k in range(57)]+[(140, -6)], y, y+1, S['hill'] if i == 0 else mat(f'h{i}', [(0,0,0), (.13,.09,.06), (.34,.2,.14)][i], 1))
    curtain(-.5, 6.75, .75, 6.75, 3.5, S['linen'], 9); box(2.6, 9.5, 1.5, 4, .1, 3.4, S['wine'], 0); table_round(-.3, 4.0, .85, .42, S['stone']); h = vase(-.3, 4.1, .42, 1.1, S['terracotta']); branches(-.3, 4.1, .42+h, .95, S['leaf'], S['twig'], 14, .75, .06, 3, 32); stack(.2, 3.75, .42, S, 2, 1); sofa(-3.1, 3.6, 2.6, S['velvet'], radians(82), 3); box(-.6, 4, .01, 6, 4, .02, S['rug'], 0)
    sun(122, 14, 9); lamp(2.6, 8.4, 2.4, 40, .2); camera((.7, -1.5, 1.35), (-.1, 6, 1.35), 27); return 1300, 1030, .2

def terrace(S):
    world((.16,.2,.32), (1,.5,.25), 1.0); [prism([(-160, -6)]+[(-160+5*k, h*(.5+.3*sin(k*.2+i*2)+.15*sin(k*.6))) for k in range(65)]+[(160, -6)], y, y+1, mat(f'h{i}', [(.05,.045,.02), (.15,.1,.06), (.36,.2,.14)][i], 1)) for i, (y, h) in enumerate(((70, 5), (110, 10), (160, 18)))]
    box(4.5, 8, -.1, 9, 26, .2, S['floor'], .02); w = box(-15, 8, -.3, 30, 26, .3, S['water'], 0); n = S['water'].node_tree; t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.6; b = n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .12; n.links.new(t.outputs['Fac'], b.inputs['Height']); n.links.new(b.outputs[0], n.nodes['Principled BSDF'].inputs['Normal'])
    box(5.6, 9, 3.3, 6.4, 9, .4, S['sand'], .02); box(3.0, 12.9, 1.55, .8, .8, 3.1, S['stone'], .01); wall(4.6, 13.4, 3.1, 7.6, .3, S['burgundy'], [(7.2, 2.6, 2.8, 'rect', 0), (10.8, 2.6, 2.8, 'rect', 0)], 'x'); wall(3, 8, 3.1, 13.2, .3, S['burgundy']); box(9.6, 9, 1.5, .1, 9, 3.1, S['sand'], 0); lamp(8.8, 9, 2.4, 150, .3)
    for y in (4.2, 6.2): puff(2.1, y, .24, 2.1, .95, .34, S['velvet'], 0, .25); puff(2.85, y, .47, .5, .8, .16, S['velvet'], 0, .45)
    cyl(2.2, 5.2, 0, .24, .38, S['stone'], .02); vase(4.4, 8.2, 0, 1.6, S['ivory'], 1); branches(4.4, 8.2, .78, 2.0, S['leaf'], S['twig'], 16, .55, .08, 8, 60); cyl(5.6, 10.6, .7, .8, .06, S['oak']); cyl(5.6, 10.6, 0, .2, .7, S['oak']); [chair(5.6+1.1*cos(a), 10.6+1.1*sin(a), S['linen'], S, a-pi/2) for a in (0, 1.6, 3.1, 4.7)]
    sun(200, 10, 6); camera((-1.6, -1.6, 1.45), (1.6, 8, 1.2), 25); return 1600, 1000, .1

def still_life(S, items, wallm, bw=False, size=(1100, 1290), exp=.2):
    world((.05,.05,.06), (.08,.07,.06), .6); box(0, 1.6, 1.2, 8, .1, 5, S[wallm], 0); box(0, .4, -.05, 8, 3, .1, S['stone'], .01)
    items(); area((-2.4, -1.0, 2.6), (0, .3, .4), .7, .7, 95); area((2.4, -.6, 1.2), (0, .3, .4), .5, 1, 9, (1,.8,.6)); camera((0, -2.3, .62), (0, .4, .46), 50, 2.6, 5); return (*size, exp, bw)
def portrait_1(S): return still_life(S, lambda: (vase(0, .4, 0, 1.9, S['black']), branches(0, .4, .58, .55, S['leaf'], S['twig'], 9, .6, .05, 2)), 'ivory', True)
def portrait_2(S): return still_life(S, lambda: (ball(-.12, .4, .24, .24, S['ivory']), cyl(.25, .55, 0, .13, .75, S['ink']), ball(.25, .55, .86, .11, S['stone'])), 'grey_', True)
def portrait_3(S): return still_life(S, lambda: (prism([(a*.55, z*.55) for a, z in arch_pts(0, 1.0, 1.55)], .5, .75, S['stone']), ball(0, .28, .15, .15, S['black'])), 'ivory', True)
def portrait_4(S): return still_life(S, lambda: (vase(-.2, .5, 0, 1.7, S['ivory'], 1), vase(.24, .3, 0, 1.5, S['ink'], 2), cyl(.24, .8, 0, .2, .3, S['stone'])), 'grey_', True)
def mat_stone(S): return still_life(S, lambda: [box(-.25+i*.22, .3+i*.12, .32+.05*i, .30, .06, .64+.1*i, m, .006, .25) for i, m in enumerate((S['stone'], S['redstone'], S['oak']))], 'burgundy', size=(700, 730))
def mat_light(S): return still_life(S, lambda: (prism([(a*.5, z*.5) for a, z in arch_pts(0, 1.0, 1.7)], .5, .8, S['terracotta']), ball(.1, .2, .13, .13, S['ivory'])), 'sand', size=(700, 730))
def mat_human(S): return still_life(S, lambda: (stack(0, .35, 0, S, 4, 1, .5), vase(.05, .35, .11, 1.0, S['terracotta']), branches(.05, .35, .42, .5, S['redleaf'], S['twig'], 9, .6, .045, 5)), 'olive', size=(700, 730))

SCENES = [hero, still_living, still_kitchen, still_dining, still_bath, still_bedroom, forma_living, forma_kitchen, forma_dining, forma_bath, forma_hall,
          line_bar, line_dining, line_lounge, line_hall, sable_living, sable_bedroom, sable_hall, featured, ombra_kitchen, ombra_bath, ombra_bedroom, terrace,
          forma_tall, line_tall, view_room, study_wide, study_desk, study_samples, studio_contact, atrium,
          portrait_1, portrait_2, portrait_3, portrait_4, mat_stone, mat_light, mat_human]

if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1]); draft = '--draft' in sys.argv; want = [a for a in sys.argv[2:] if a[0] != '-']; os.makedirs(out, exist_ok=True)
    for fn in SCENES:
        if want and fn.__name__ not in want: continue
        t = time.time(); reset(); S = std(); S['clayp'] = mat('clayp', C['clay'], .9, kind='plaster'); S['clay'] = S['clayp']; S['grey_'] = mat('grey_', (.12,.12,.12), .9, kind='plaster')
        try:
            r = fn(S); w, h, e = r[:3]; k = .4 if draft else .85
            dev = render(os.path.join(out, fn.__name__.replace('_', '-')+'.jpg'), int(w*k), int(h*k), 24 if draft else 48, e+.55, bw=len(r) > 3 and r[3])
            print('DONE', fn.__name__, dev, round(time.time()-t, 1), 's', flush=True)
        except Exception as ex:
            import traceback; print('FAIL', fn.__name__, flush=True); traceback.print_exc()
