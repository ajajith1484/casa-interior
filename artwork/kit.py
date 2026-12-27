"""Small Blender kit used to render every image on the site (original artwork).
Rooms: x is left/right, y is depth away from the camera, z is up. Units are metres."""
import bpy, math, random
from math import sin, cos, pi, radians
from mathutils import Vector

MATS = {}
C = dict(burgundy=(.115,.008,.012), wine=(.060,.004,.008), olive=(.150,.125,.042), sand=(.50,.36,.22),
         ivory=(.62,.52,.38), terracotta=(.30,.075,.035), walnut=(.085,.035,.016), oak=(.33,.19,.09),
         stone=(.52,.40,.27), ink=(.012,.010,.010), moss=(.055,.055,.018), clay=(.24,.10,.05), grey=(.2,.2,.2))

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear()

def mat(name, col, rough=.6, metal=0, kind='plain', emit=0, sheen=0, scale=1.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if sheen:
        b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Roughness'].default_value = .35
        b.inputs['Sheen Tint'].default_value = (*[min(1, c*5+.05) for c in col], 1)
    if emit:
        b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if kind != 'plain':
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp.inputs[0])
        n = N.new('ShaderNodeTexNoise'); L.new(mp.outputs[0], n.inputs['Vector'])
        n.inputs['Detail'].default_value = 8
        r = N.new('ShaderNodeValToRGB'); L.new(n.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
        bp = N.new('ShaderNodeBump'); L.new(n.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
        lo, hi, s, st = {'plaster': (.86, 1.12, 1.6, .22), 'stone': (.55, 1.25, 3.2, .06), 'wood': (.6, 1.3, 2.2, .10),
                         'fabric': (.85, 1.15, 90, .35), 'boucle': (.75, 1.2, 55, .9), 'rug': (.6, 1.3, 38, 1.0)}[kind]
        n.inputs['Scale'].default_value = s*scale; bp.inputs['Strength'].default_value = st
        bp.inputs['Distance'].default_value = .02 if kind in ('boucle', 'rug') else .008
        r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .70
        r.color_ramp.elements[0].color = (*[c*lo for c in col], 1); r.color_ramp.elements[1].color = (*[min(1, c*hi) for c in col], 1)
        if kind == 'wood': mp.inputs['Scale'].default_value = (14, 14, .7)
        if kind == 'stone': mp.inputs['Scale'].default_value = (1, 1, 3.2); n.inputs['Distortion'].default_value = .8
    MATS[name] = m; return m

def std():
    return dict(
        burgundy=mat('burgundy', C['burgundy'], .75, kind='plaster'), wine=mat('wine', C['wine'], .7, kind='plaster'),
        olive=mat('olive', C['olive'], .8, kind='plaster'), sand=mat('sand', C['sand'], .85, kind='plaster'),
        ivory=mat('ivory', C['ivory'], .85, kind='plaster'), terracotta=mat('terracotta', C['terracotta'], .8, kind='plaster'),
        walnut=mat('walnut', C['walnut'], .42, kind='wood'), oak=mat('oak', C['oak'], .5, kind='wood'),
        stone=mat('stone', C['stone'], .38, kind='stone'), floor=mat('floor', (.44,.31,.19), .20, kind='stone', scale=.35),
        redstone=mat('redstone', (.16,.03,.022), .22, kind='stone', scale=1.4), ink=mat('ink', C['ink'], .4),
        velvet=mat('velvet', (.062,.003,.007), .8, kind='fabric', sheen=.35), green=mat('green', C['moss'], .8, kind='fabric', sheen=.35),
        boucle=mat('boucle', (.58,.48,.36), .95, kind='boucle', sheen=.3), linen=mat('linen', (.66,.55,.41), .9, kind='fabric'),
        rug=mat('rug', (.46,.35,.23), 1, kind='rug'), redrug=mat('redrug', (.11,.009,.012), 1, kind='rug'),
        brass=mat('brass', (.62,.36,.12), .25, 1), black=mat('black', (.015,.013,.012), .35), leaf=mat('leaf', (.07,.075,.02), .6),
        redleaf=mat('redleaf', (.16,.02,.02), .6), twig=mat('twig', (.09,.05,.03), .8),
        glow=mat('glow', (1,.55,.22), .5, emit=9), globe=mat('globe', (1,.72,.42), .5, emit=3), hill=mat('hill', (.05,.055,.025), 1),
        ceiling=mat('ceiling', (.66,.60,.52), .9), paper=mat('paper', (.7,.62,.5), .9), water=mat('water', (.03,.045,.045), .04))

def obj(me, name, m=None, loc=(0,0,0), rot=(0,0,0), smooth=True):
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    return o

def box(cx, cy, cz, sx, sy, sz, m, bev=.008, rz=0, seg=2):
    v = [(x*sx/2, y*sy/2, z*sz/2) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    f = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me = bpy.data.meshes.new('box'); me.from_pydata(v, [], f); o = obj(me, 'box', m, (cx,cy,cz), (0,0,rz), smooth=bev > .03)
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = min(bev, min(sx,sy,sz)*.49); b.segments = seg
    return o

def puff(cx, cy, cz, sx, sy, sz, m, rz=0, k=.36):
    """Soft upholstered block."""
    o = box(cx, cy, cz, sx, sy, sz, m, bev=min(sx,sy,sz)*k, rz=rz, seg=6)
    s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1
    return o

def lathe(prof, m, loc, n=64, sx=1, sy=1, thick=0):
    v = [(r*cos(2*pi*i/n)*sx, r*sin(2*pi*i/n)*sy, z) for r, z in prof for i in range(n)]
    f = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    f += [tuple(reversed(range(n)))] if prof[0][0] > .001 else []
    if not thick and prof[-1][0] > .001: f.append(tuple(range((len(prof)-1)*n, len(prof)*n)))
    me = bpy.data.meshes.new('lathe'); me.from_pydata(v, [], f); me.validate()
    o = obj(me, 'lathe', m, loc)
    if thick:
        s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = thick
    e = o.modifiers.new('e', 'EDGE_SPLIT'); e.split_angle = radians(50)
    return o

def cyl(x, y, z0, r, h, m, bev=.012, n=64):
    b = min(bev, r*.4, h*.4)
    return lathe([(r-b, 0), (r-b*.3, b*.3), (r, b), (r, h-b), (r-b*.3, h-b*.3), (r-b, h)], m, (x,y,z0), n)

def tube(pts, r, m, res=3, cyclic=False):
    c = bpy.data.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyclic; s.use_smooth = True
    o = bpy.data.objects.new('tube', c); bpy.context.collection.objects.link(o); c.materials.append(m); return o

def prism(pts, y0, y1, m=None, axis='y'):
    """Extrude an x/z outline along y (or a y/z outline along x)."""
    n = len(pts); g = (lambda a, z, d: (a, d, z)) if axis == 'y' else (lambda a, z, d: (d, a, z))
    v = [g(a, z, y0) for a, z in pts] + [g(a, z, y1) for a, z in pts]
    f = [tuple(range(n)), tuple(reversed(range(n, 2*n)))] + [(i, i+n, (i+1)%n+n, (i+1)%n) for i in range(n)]
    me = bpy.data.meshes.new('prism'); me.from_pydata(v, [], f); me.update()
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return obj(me, 'prism', m, smooth=False)

def arch_pts(c, w, h, n=28):
    r = w/2; s = h-r
    return [(c-r, -.05), (c+r, -.05)] + [(c+r*cos(a), s+r*sin(a)) for a in [pi*i/n for i in range(n+1)]]

def wall(a0, a1, h, at, thick, m, openings=(), axis='y', z0=0):
    """Wall on the plane axis=at. openings: (centre, width, height, 'arch'|'rect', sill)."""
    o = prism([(a0, z0), (a1, z0), (a1, h), (a0, h)], at, at+thick, m, axis)
    for c, w, hh, kind, sill in openings:
        p = arch_pts(c, w, hh) if kind == 'arch' else [(c-w/2, sill-.05*(sill == 0)), (c+w/2, sill-.05*(sill == 0)), (c+w/2, hh), (c-w/2, hh)]
        k = prism(p, min(at, at+thick)-.3, max(at, at+thick)+.3, None, axis); k.hide_render = True; k.hide_set(True)
        b = o.modifiers.new('cut', 'BOOLEAN'); b.object = k; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
    return o

def curtain(x0, y0, x1, y1, h, m, folds=9, amp=.055, z0=.02):
    n = folds*14; d = Vector((x1-x0, y1-y0)); L = d.length; d /= L; p = Vector((-d.y, d.x)); v = []; rows = 7
    for j in range(rows+1):
        for i in range(n+1):
            t = i/n; a = amp*(.75+.25*(1-j/rows))*sin(2*pi*folds*t + .5*sin(7*t+j*.12)); q = Vector((x0, y0))+d*L*t+p*a
            v.append((q.x, q.y, z0+(h-z0)*j/rows))
    f = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(rows) for i in range(n)]
    me = bpy.data.meshes.new('curtain'); me.from_pydata(v, [], f); return obj(me, 'curtain', m)

def sofa_arc(cx, cy, r, a0, a1, n, m, depth=.95, cushions=None):
    """Curved sofa: soft segments around an arc, back on the outside."""
    for i in range(n):
        a = radians(a0+(a1-a0)*(i+.5)/n); w = r*abs(radians(a1-a0))/n*1.10
        puff(cx+r*cos(a), cy+r*sin(a), .27, w, depth, .40, m, a-pi/2)
        rb = r+depth*.40; puff(cx+rb*cos(a), cy+rb*sin(a), .50, w*1.12, .34, .62, m, a-pi/2, .45)
        if cushions and i % 2 == 0:
            rc = r+depth*.12; q = puff(cx+rc*cos(a), cy+rc*sin(a), .64, .46, .15, .42, cushions, a-pi/2+.15, .48); q.rotation_euler[0] = -.25

def sofa(cx, cy, w, m, rz=0, n=3, cushions=None, depth=1.0):
    d = lambda x, y: (cx+x*cos(rz)-y*sin(rz), cy+x*sin(rz)+y*cos(rz))
    for i in range(n):
        x = (i-(n-1)/2)*w/n
        p = d(x, 0); puff(*p, .27, w/n*1.02, depth, .40, m, rz)
        p = d(x, depth*.40); puff(*p, .52, w/n*1.02, .32, .62, m, rz, .45)
    for s in (-1, 1):
        p = d(s*(w/2+.05), .02); puff(*p, .36, .30, depth*1.02, .58, m, rz, .46)
        if cushions:
            p = d(s*w*.34, .16); q = puff(*p, .66, .48, .16, .44, cushions, rz+s*.2, .48); q.rotation_euler[0] = -.25

def armchair(cx, cy, m, rz=0, s=1):
    lathe([(.30*s, .06), (.40*s, .10), (.43*s, .30), (.40*s, .42), (.30*s, .47), (0, .48)], m, (cx, cy, 0))
    for i in range(17):
        a = rz+radians(-112+224*i/16)+pi/2
        puff(cx+.43*s*cos(a), cy+.43*s*sin(a), .43, .25*s, .24*s, .66-.12*abs(i-8)/8, m, a-pi/2, .47)

def table_round(cx, cy, r, h, m, legs=3, lr=.17):
    cyl(cx, cy, h-.10, r, .10, m, .03)
    for i in range(legs):
        a = 2*pi*i/legs+.5; cyl(cx+r*.55*cos(a), cy+r*.55*sin(a), 0, lr, h-.09, m, .01)

def vase(x, y, z, s, m, shape=0):
    P = [[(.05,0),(.10,.02),(.155,.11),(.15,.19),(.09,.27),(.05,.30),(.055,.33),(.045,.33),(.04,.29)],
         [(.07,0),(.09,.01),(.13,.15),(.15,.32),(.12,.44),(.09,.48),(.10,.50),(.085,.50),(.08,.46)],
         [(.06,0),(.07,.01),(.06,.12),(.045,.28),(.05,.36),(.04,.36),(.035,.28)]][shape]
    out = []
    for i in range(len(P)-1):
        for t in range(5): out.append((P[i][0]+(P[i+1][0]-P[i][0])*t/5, P[i][1]+(P[i+1][1]-P[i][1])*t/5))
    out.append(P[-1]); o = lathe([(r*s, h*s) for r, h in out], m, (x,y,z), 48, thick=.004)
    sm = o.modifiers.new('sm', 'SMOOTH'); sm.iterations = 6; o.modifiers.move(len(o.modifiers)-1, 0); return P[-1][1]*s

def branches(x, y, z, h, m, twig, n=9, spread=.55, leaf=.05, seed=1, density=26):
    R = random.Random(seed); v = []; f = []
    for _ in range(n):
        a = R.random()*2*pi; lean = spread*(.35+.65*R.random()); H = h*(.6+.4*R.random()); p = []
        for i in range(9):
            t = i/8; p.append(Vector((x+cos(a)*lean*H*t**1.5+R.uniform(-.01,.01), y+sin(a)*lean*H*t**1.5+R.uniform(-.01,.01), z+H*t*(1-.12*t))))
        tube(p, .0035*max(1, h), twig, 1)
        for _ in range(density):
            t = .25+.75*R.random(); k = min(7, int(t*8)); c = p[k].lerp(p[k+1], t*8-k)
            d = Vector((R.gauss(0,1), R.gauss(0,1), R.gauss(.3,.8))).normalized(); u = d.cross(Vector((R.random()-.5, R.random()-.5, R.random()))).normalized()
            l = leaf*(.7+.7*R.random()); w = l*.20; b = len(v); s = c+d*l*.2
            v += [s, s+d*l*.5+u*w, s+d*l, s+d*l*.5-u*w]; f.append((b, b+1, b+2, b+3))
    me = bpy.data.meshes.new('leaves'); me.from_pydata(v, [], f); obj(me, 'leaves', m, smooth=False)

def books(x, y, z, w, S, seed=0, h=.24, d=.17, rz=0):
    R = random.Random(seed); cols = [S['burgundy'], S['paper'], S['walnut'], S['sand'], S['ink'], S['olive']]; t = 0
    while t < w:
        b = R.uniform(.015, .045); k = h*R.uniform(.75, 1.05)
        box(x+(t+b/2)*cos(rz), y+(t+b/2)*sin(rz), z+k/2, b*.94, d*R.uniform(.85, 1), k, R.choice(cols), .002, rz); t += b

def stack(x, y, z, S, n=3, seed=0, s=.30):
    R = random.Random(seed); cols = [S['burgundy'], S['paper'], S['ink'], S['sand']]
    for i in range(n):
        t = R.uniform(.018, .035); box(x, y, z+t/2, s*(1-.07*i), s*.75*(1-.07*i), t, cols[(i+seed) % 4], .002, R.uniform(-.2, .2)); z += t
    return z

def pendant(x, y, z, top, r, m, S, glow=True):
    prof = [(r*cos(t), r*.62*sin(t)) for t in [i*pi/2/14 for i in range(15)]]
    lathe([(max(a, .02), b) for a, b in prof], m, (x,y,z), thick=.008); tube([(x,y,z+r*.6), (x,y,top)], .006, S['black'])
    if glow: ball(x, y, z+.05, r*.22, S['globe']); lamp(x, y, z-.03, 18*r, .08)

def ball(x, y, z, r, m, sz=1):
    return lathe([(max(.0005, r*cos(t)), r*sz*sin(t)) for t in [-pi/2+pi*i/24 for i in range(25)]], m, (x,y,z), 48)

def mushroom(x, y, z, h, m, S, r=.2):
    cyl(x, y, z, r*.5, .03, m); tube([(x,y,z), (x,y,z+h)], .012, m); q = r
    lathe([(max(.01, q*cos(t)), q*.62*sin(t)) for t in [i*pi/2/12 for i in range(13)]], m, (x,y,z+h-.04), thick=.006); lamp(x, y, z+h-.05, 5, .05)

def stool(x, y, m, S, h=.66):
    cyl(x, y, h-.13, .20, .16, m, .06); cyl(x, y, .02, .15, h-.14, S['walnut'], .01); cyl(x, y, 0, .19, .03, S['black'])

def chair(x, y, m, S, rz=0):
    for i in range(7):
        a = rz+radians(-85+170*i/6)+pi/2; puff(x+.25*cos(a), y+.25*sin(a), .64, .16, .10, .34, m, a-pi/2, .45)
    cyl(x, y, .38, .27, .13, m, .05)
    for a in (.8, 2.3, 3.9, 5.5): tube([(x+.2*cos(a+rz), y+.2*sin(a+rz), .4), (x+.24*cos(a+rz), y+.24*sin(a+rz), 0)], .016, S['walnut'])

def art(x, y, z, w, h, S, seed=0, rz=0, axis='y', base='ivory', shape='wine'):
    flat = lambda a, b, c, sx, sy, sz, m: box(x+(a if axis == 'y' else b), y+(b if axis == 'y' else a), z+c, sx if axis == 'y' else sy, sy if axis == 'y' else sx, sz, m, .004)
    flat(0, 0, 0, w+.06, .04, h+.06, S['walnut']); s = -1
    d = s if axis == 'y' else (1 if x < 0 else -1)
    flat(0, d*.022, 0, w, .01, h, S[base])
    n = 24; r = w*.42; pts = [(r*cos(pi*i/n), r*1.25*sin(pi*i/n)-h*.28) for i in range(n+1)]
    if axis == 'y': prism([(x+a, z+b) for a, b in pts], y-.034, y-.026, S[shape])
    else: prism([(y+a, z+b) for a, b in pts], x+d*.026, x+d*.034, S[shape], 'x')

def lamp(x, y, z, watts, r=.1, col=(1,.58,.28)):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = watts; l.shadow_soft_size = r; l.color = col
    o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = (x,y,z); return o

def area(loc, target, w, h, watts, col=(1,.72,.45)):
    l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; l.energy = watts; l.color = col
    o = bpy.data.objects.new('a', l); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o

def sun(az, el, strength=9, col=(1,.70,.44), size=.6):
    """az: compass direction the light comes from, 180 = from the left (-x), 270 = from the camera side."""
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = strength; l.color = col; l.angle = radians(size)
    o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o)
    d = Vector((cos(radians(az))*cos(radians(el)), sin(radians(az))*cos(radians(el)), sin(radians(el))))
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()

def world(top=(.20,.24,.34), low=(1,.56,.30), k=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0])
    r = N.new('ShaderNodeValToRGB'); L.new(sp.outputs['Z'], r.inputs[0]); e = r.color_ramp.elements
    e[0].position = 0; e[0].color = (*low, 1); e[1].position = .55; e[1].color = (*top, 1); L.new(r.outputs[0], N['Background'].inputs[0]); N['Background'].inputs[1].default_value = k

def hills(S, x=-60, seed=3):
    R = random.Random(seed)
    for i, (dx, h) in enumerate(((0, 5), (-40, 9), (-90, 16))):
        m = mat(f'hill{i}', [(.05,.05,.02), (.14,.10,.06), (.36,.22,.15)][i], 1); p = [(-120, -6)]
        for k in range(61): p.append((-120+4*k, h*(.45+.3*sin(k*.21+i*2)+.2*sin(k*.53+i))+R.uniform(-.2,.2)*(3-i)*.6))
        prism(p+[(120, -6)], x+dx, x+dx-1, m, 'x')

def camera(loc, target, lens=26, dof=None, fstop=4):
    c = bpy.data.cameras.new('c'); c.lens = lens*1.2; c.clip_end = 500; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if dof: c.dof.use_dof = True; c.dof.focus_distance = dof; c.dof.aperture_fstop = fstop
    return o

def render(path, w, h, samples, exposure=0, look='AgX - Medium High Contrast', bw=False):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; dev = 'CPU'
    try:
        p.compute_device_type = 'ONEAPI'; p.refresh_devices()
        gpus = [d for d in p.devices if d.type == 'ONEAPI']
        for d in p.devices: d.use = d.type == 'ONEAPI'
        if gpus: s.cycles.device = 'GPU'; dev = gpus[0].name
    except Exception as e: print('gpu unavailable', e)
    s.render.threads_mode = 'FIXED'; s.render.threads = 10
    s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.max_bounces = 7
    s.cycles.sample_clamp_indirect = 4; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .02
    s.render.resolution_x = w; s.render.resolution_y = h; s.view_settings.view_transform = 'AgX'; s.view_settings.exposure = exposure
    try: s.view_settings.look = look
    except TypeError: pass
    s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 88
    if bw: s.render.image_settings.color_mode = 'BW'
    s.render.filepath = path; bpy.ops.render.render(write_still=True); return dev
