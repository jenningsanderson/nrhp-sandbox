#!/usr/bin/env python3
# 02000048 Montana State Arsenal, Armory and Drill Hall, 1100 North Main --
# MANUAL bespoke sculpt, Lewis & Clark test group A. Evidence read/viewed:
# nomination Section 7 + Photos (1941 aerial, c.1949 front, Oct 2000 front/
# entry/detail). Two-story seven-bay Art Moderne poured concrete, 148x153 ft,
# flat roof + short parapet, raised arched drill-hall roof, white main body
# with blue/black/gray highlighting, decorative bands above 2nd-story windows
# and parapet, water table, recessed central entry framed by four pilasters
# continuing beyond roofline with stepped Moderne tops, three double doors,
# flanking stepped-back bays (3 windows / 1 / 2 per level), 12x12-light double
# casements with 12-light transoms, serrated ribbed panels between floors,
# east elevation 8 first-story openings (garage door center) / 9 second,
# west 5+5, north 6+6, chimney near northwest, 1989 stair tower west north end.
# Footprint-rooted on candidate GERS 16e71681-e607-4dd2-8514-3d012f5ef647,
# 14.6 m, score 25.3, area ~2355 m2 (148x153 ft = 2103 m2), height 5.98 m
# (understates two tall stories; eave set from photo/story proportions).
# Plan rotated ~29 deg: front (SE) stepped edges 5-15, NE side edge 16,
# rear (NW) edge 0, SW side edges 1-4.
import math, sys
sys.path.insert(0, 'pipeline/manual')
from _lewis_clark_a_builder import B, finish, ROOT
from _oregon_tranche1_helpers import panels, band

REF = '02000048'; GERS = '16e71681-e607-4dd2-8514-3d012f5ef647'
b = B(REF, wall=(0.92, 0.90, 0.86), roof=(0.45, 0.46, 0.48),
      trim=(0.35, 0.42, 0.52), accent=(0.14, 0.20, 0.28))
b.colors['brick'] = (0.55, 0.57, 0.60)   # gray highlight
b.colors['stone'] = (0.62, 0.64, 0.66)
b.colors['door'] = (0.20, 0.24, 0.30)
b.colors['glass'] = (0.18, 0.26, 0.34)

EAVE = 8.6
b.walls(EAVE, mat='wall')
band(b, 0.0, 0.85, 'stone', 0.08)        # water table
band(b, 3.95, 4.55, 'trim', 0.10)        # serrated panel band between floors
band(b, 7.85, 8.35, 'trim', 0.12)        # decorative band above 2nd-story windows
b.flat_roof(EAVE, mat='roof')            # flat roof + parapet fascia

# --- raised arched drill-hall roof (73x102 ft hall), axis NW-SE ---
cx, cy = -3.0, 6.0
u = (math.cos(math.radians(29)), math.sin(math.radians(29)))    # along front
v = (-math.sin(math.radians(29)), math.cos(math.radians(29)))   # toward rear NW
for i in range(12):
    t0, t1 = i/12, (i+1)/12
    def pt(t, s, h):
        x = cx + u[0]*(t-0.5)*25 + v[0]*s
        y = cy + u[1]*(t-0.5)*25 + v[1]*s
        return [x, h, -y]
    h0 = EAVE + 3.1*math.sin(math.pi*t0)**0.9  # render1: vault invisible
    h1 = EAVE + 3.1*math.sin(math.pi*t1)**0.9
    b.quad('stone', pt(t0, -15, h0), pt(t1, -15, h1), pt(t1, 15, h1), pt(t0, 15, h0))

# --- fenestration per Section 7 bay counts, two tall levels ---
# front stepped bays (edges 5,6 west flank; 10,11,15 east flank)
for edge, count in [(5, 3), (6, 2), (11, 3), (15, 2)]:  # JUDGE FIX: edge 10 is the entry bay (windows sat behind pilasters); edge 11 = 3 east flank bays
    panels(b, edge, count, 1.05, 3.75, w=1.35)
    panels(b, edge, count, 4.85, 7.55, w=1.35)
# east (NE) elevation edge 16: 8 first-story (garage center), 9 second
panels(b, 16, 8, 1.05, 3.75, w=1.35, doors={3, 4})
panels(b, 16, 9, 4.85, 7.55, w=1.35)
# west (SW) elevation edge 1: 5 + 5
panels(b, 1, 5, 1.05, 3.75, w=1.35)
panels(b, 1, 5, 4.85, 7.55, w=1.35)
# north (rear) edge 0: 6 + 6 (third level exposed by slope, simplified)
panels(b, 0, 6, 1.05, 3.75, w=1.2)
panels(b, 0, 6, 4.85, 7.55, w=1.2)

# --- recessed central entry: four pilasters beyond roofline, 3 double doors ---
# front-center point on edge 10/11 junction area, facing SE (normal -v)
ex, ey = 6.5, -18.8  # render2 fix: entry centred on SE front wall (edges 11-12)
for i in range(4):
    s = (i-1.5)*3.1
    px, py = ex + u[0]*s - v[0]*1.45, ey + u[1]*s - v[1]*1.45  # render2 fix: pilasters were inside front wall
    yaw = math.atan2(u[1], u[0])
    b.box('wall', px, py, 0, 10.1, 0.85, 0.85, yaw=yaw)          # pilaster
    b.box('trim', px, py, 9.2, 10.45, 0.55, 0.55, yaw=yaw)       # stepped Moderne top
    b.box('trim', px, py, 0, 8.6, 0.30, 0.95, yaw=yaw)           # blue/gray reveal
for i in range(3):
    s = (i-1)*3.1
    px, py = ex + u[0]*s - v[0]*1.15, ey + u[1]*s - v[1]*1.15
    yaw = math.atan2(u[1], u[0])
    b.box('door', px, py, 0.35, 3.55, 1.9, 0.35, yaw=yaw)        # double door
    b.box('glass', px, py, 4.85, 7.55, 1.9, 0.35, yaw=yaw)       # 16x16 window above
    b.box('trim', px, py, 3.85, 4.45, 1.9, 0.38, yaw=yaw)        # recessed panel
# entry steps + knee walls
for i in range(3):
    px, py = ex - v[0]*(2.0+i*0.55), ey - v[1]*(2.0+i*0.55)
    b.box('stone', px, py, 0, 0.35-i*0.10, 11.5, 0.6, yaw=math.atan2(u[1], u[0]))
for s in (-6.2, 6.2):
    px, py = ex + u[0]*s - v[0]*2.2, ey + u[1]*s - v[1]*2.2
    b.box('stone', px, py, 0, 1.05, 0.7, 3.2, yaw=math.atan2(u[1], u[0]))

# --- chimney near northwest + 1989 stair tower (west, north end) ---
b.box('stone', -24.0, 18.0, EAVE, EAVE+2.6, 1.6, 1.6, yaw=math.radians(29))
b.box('wall', -27.5, 4.5, 0, EAVE, 3.6, 3.6, yaw=math.radians(29))
b.box('trim', -27.5, 4.5, 7.85, 8.35, 3.9, 3.9, yaw=math.radians(29))

# JUDGE FIX: wrought-iron signage band above entry (Section 7: HEADQUARTERS
# MONTANA NATIONAL GUARD; lettering as band, not fabricated text) + flagpole.
px, py = ex - v[0]*1.55, ey - v[1]*1.55
b.box('accent', px, py, 8.05, 8.55, 10.5, 0.22, yaw=math.atan2(u[1], u[0]))
fx_, fy_ = ex - v[0]*7.5, ey - v[1]*7.5
b.box('stone', fx_, fy_, 0, 11.5, 0.18, 0.18)
b.box('trim', fx_+0.85, fy_, 10.2, 11.3, 1.7, 0.08, yaw=math.atan2(u[1], u[0]))
out = ROOT / 'models/montana/lewis_and_clark/models-by-gers' / f'{GERS}.gltf'
finish(b, out, sys.argv[1] if len(sys.argv) > 1 else f'{REF}-render2.png',
       az=float(sys.argv[2]) if len(sys.argv) > 2 else 45)
