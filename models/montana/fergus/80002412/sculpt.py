#!/usr/bin/env python3
"""Culver Studio, 212 5th Ave N, Lewistown (1899). Bespoke manual model.
Evidence: nomination Text S7 (read); Photos pp.1,3 viewed (front facade looking
south; painted CULVER STUDIO sign on side wall looking north).
Form: 2-story brick, rectangular, sandstone foundation, FLAT roof with decorative
brick corbelling at front roofline, windows below brick relieving arches w/
sandstone keystones/sills, front: 2 fixed ground windows (covered transoms) +
2 smaller fixed 2nd-floor (open transoms) + main door + upper balcony door
(balcony removed), side 1/1 double-hung, daylight printing hoods in 2nd-story
south+west corner windows, glassed camera room extending from north side,
outdoor stairway (original) + later enclosed entry, rear wooden living quarters.
Footprint 19.8 x 9.8m: e2 = NE front (9.8m), e1 = SE sign side, e3 = NW side, e0 = SW rear."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'f6576a7b-257d-48bd-be4e-52b044282e6a','version':2,
  'outline':[[-109.4293117,47.0637342],[-109.4292234,47.063669],[-109.4290305,47.0637901],[-109.4291188,47.0638553],[-109.4293117,47.0637342]]},
]
footprints.use(FOOTPRINTS, name='Culver Studio')
from _batch2_finish import finish, panels

def openings(b, edge_idx, count, h0, h1, w=0.9, arch=False, door_at=None):
    """Bespoke openings with deeper offsets than builder default so trim/glass
    do not z-fight in painter renders (render1 bowtie artifact)."""
    a, c = b.edges()[edge_idx]; n, L = b.outward(a, c)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    for k in range(count):
        t = (k+1)/(count+1); m = "door" if door_at is not None and k == door_at else "glass"
        hh0 = 0.05 if m == "door" else h0
        pts2 = [(-w/2, hh0), (w/2, hh0), (w/2, h1)]
        if arch:
            for i in range(1, 7):
                ang = math.pi*i/6; pts2.append((w/2*math.cos(ang), h1+w/2*math.sin(ang)*0.8))
            pts2.append((-w/2, h1))
        else:
            pts2.append((-w/2, h1))
        for scale, mm, off in [(1.28, "trim", 0.05), (1.0, m, 0.16)]:
            cx2 = a[0]+(c[0]-a[0])*t+n[0]*off; cy2 = a[1]+(c[1]-a[1])*t+n[1]*off
            poly = [[cx2+d[0]*u*scale, h, -(cy2+d[1]*u*scale)] for u, h in pts2]
            cen = [sum(p[i] for p in poly)/len(poly) for i in range(3)]
            for i in range(len(poly)):
                b.tri(mm, cen, poly[i], poly[(i+1) % len(poly)])

def prism_roof(b, eave, ridge, axis):
    """True gable prism over footprint rectangle: 2 slopes + gable triangles,
    replacing builder fan roof which read as hip/pyramid in render1."""
    ax = axis; perp = [-ax[1], ax[0]]
    proj = [(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
    side = [(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
    a0, a1, s0, s1 = min(proj)-0.35, max(proj)+0.35, min(side)-0.35, max(side)+0.35
    def pt(aa, ss): return [b.cx+ax[0]*aa+perp[0]*ss, b.cy+ax[1]*aa+perp[1]*ss]
    for ss in (s0, s1):
        b.quad("roof", b.P(pt(a0, ss), eave), b.P(pt(a1, ss), eave),
               b.P(pt(a1, (s0+s1)/2), ridge), b.P(pt(a0, (s0+s1)/2), ridge))
    for aa in (a0+0.35, a1-0.35):
        b.tri("wall", b.P(pt(aa, s0+0.35), eave), b.P(pt(aa, s1-0.35), eave),
              b.P(pt(aa, (s0+s1)/2), ridge))

b = B("80002412", wall=(0.52,0.30,0.23), roof=(0.32,0.29,0.27),
      trim=(0.80,0.74,0.62), accent=(0.45,0.38,0.30))
b.colors["glass"]=(0.38,0.5,0.57)  # daylight glass, not near-black block
EAVE = 7.3  # 2-story brick (photos); Overture ML height 4.22m rejected as 1-story read
b.walls(0.55, 0.0, "stone")            # sandstone foundation
b.walls(EAVE, 0.55, "wall")
b.walls(EAVE+0.42, EAVE-0.18, "trim", b._offset(0.14))  # corbelled parapet band
b.flat_roof(EAVE+0.42, overhang=0.12)
def panel_at(ei,t,h0,h1,w=0.95,mat="glass"):
    a,c=b.edges()[ei]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    x,y=a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t
    b.box("trim",x+n[0]*0.05,y+n[1]*0.05,h0-0.09,h1+0.09,w+0.22,0.14,yaw=yaw)
    b.box(mat,x+n[0]*0.1,y+n[1]*0.1,h0,h1,w,0.14,yaw=yaw)
    b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.3,w*0.72,0.16,yaw=yaw)  # relieving arch
# Independent review vs Photos pp.1,3 + text: front = 2 windows + door each floor
# (balcony door above main door), NOT 3+3 windows.
for t in (0.22,0.78):
    panel_at(2,t,0.95,2.75,1.05); panel_at(2,t,4.15,5.95,0.95)
panel_at(2,0.5,0.05,2.75,1.05,"door"); panel_at(2,0.5,3.9,5.95,0.95,"door")
# SE sign side (e1, from SW rear to NE front): big painted sign on upper rear
# half (Photo p.3), window bays toward the front corner only.
a, c = b.edges()[1]; n, L = b.outward(a, c)
yaw = math.atan2(c[1]-a[1], c[0]-a[0])
sx, sy = a[0]+(c[0]-a[0])*0.30+n[0]*0.13, a[1]+(c[1]-a[1])*0.30+n[1]*0.13
b.box("accent", sx, sy, 3.9, 7.0, 7.5, 0.1, yaw=yaw)  # CULVER STUDIO sign field
for t in (0.68,0.84):
    panel_at(1,t,4.15,5.85,0.9)
for t in (0.62,0.76,0.90):
    panel_at(1,t,0.95,2.65,0.9)
panel_at(1,0.45,0.05,2.65,0.95,"door")   # south-side door (text), by stair
for t in (0.25,0.5,0.75):                # NW side, sparse (undocumented bays)
    panel_at(3,t,0.95,2.65,0.9); panel_at(3,t,4.15,5.85,0.9)
panels(b, 0, 2, 0.95, 2.65, w=0.9, arch=True)  # rear
panels(b, 0, 2, 4.15, 5.85, w=0.9, arch=True)
# glassed camera room: low glazed box on north (NW e3) side toward front (photo p.1 right)
a, c = b.edges()[3]; n, L = b.outward(a, c)
gx, gy = a[0]+(c[0]-a[0])*0.30+n[0]*0.95, a[1]+(c[1]-a[1])*0.30+n[1]*0.95
# independent review: was a 5.2x3.0x2.9 dark block dwarfing the facade;
# photo glass room is a low lean-to. Sloped glazed roof.
b.box("glass", gx, gy, 0.0, 2.35, 6.0, 1.9, yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
p=lambda tt,off:[a[0]+(c[0]-a[0])*tt+n[0]*off,a[1]+(c[1]-a[1])*tt+n[1]*off]
b.quad("glass",b.P(p(0.15,0.1),3.0),b.P(p(0.45,0.1),3.0),b.P(p(0.45,2.0),2.35),b.P(p(0.15,2.0),2.35))
# outdoor stair + enclosed entry on SE side (photo p.1): entry box + inclined stair slab
a, c = b.edges()[1]; n, L = b.outward(a, c)
ex, ey = a[0]+(c[0]-a[0])*0.62+n[0]*0.85, a[1]+(c[1]-a[1])*0.62+n[1]*0.85
b.box("wall", ex, ey, 2.6, 5.1, 1.7, 1.7, yaw=yaw)  # enclosed entry, upper (Photo p.1)
for tt in (0.58,0.66):  # support posts, open below
    pp=[a[0]+(c[0]-a[0])*tt+n[0]*1.55,a[1]+(c[1]-a[1])*tt+n[1]*1.55]
    b.box("trim",pp[0],pp[1],0.0,2.6,0.16,0.16)
def SP(tt,off): return [a[0]+(c[0]-a[0])*tt+n[0]*off,a[1]+(c[1]-a[1])*tt+n[1]*off]
# inclined stair slab entry->ground (review: was detached vertical stringer)
b.quad("accent",b.P(SP(0.60,0.95),2.6),b.P(SP(0.60,1.85),2.6),
       b.P(SP(0.84,1.85),0.1),b.P(SP(0.84,0.95),0.1))
b.quad("accent",b.P(SP(0.60,1.85),2.6),b.P(SP(0.84,1.85),0.1),
       b.P(SP(0.84,1.85),0.0),b.P(SP(0.60,1.85),1.9))
finish(b, eave=EAVE, total=EAVE+0.77,
  height_source="2-story brick form from text+photos; Overture ML height 4.22m rejected (reads as 1 story)",
  gaps=["Rear interconnected wooden living quarters not separable in footprint - excluded",
        "Daylight printing hoods, transom covers, sign lettering not modeled (sign field only)",
        "Camera-room / stair placement inferred from Photos p.1; exact bays unverified",
        "Brick colour estimated from B/W photos (text: brick, sandstone trim)"],
  mismatch="Footprint 19.8 x 9.8m (195 m2, ML+OSM), 22.2m from NRHP point but road-name match 5th Ave; size plausible for studio+rear quarters merged. Height mismatch flagged above.",
  quotes=["two-story brick structure... rectangular in shape and rests upon a sandstone foundation",
          "windows are set below brick relieving arches with sandstone keystones and on sandstone sills",
          "roof is flat and there is decorative brick corbelling at the roof line on the front facade",
          "glassed-in camera room extends from the north side of the building",
          "original, though faded, sign for the CULVER STUDIO painted on the side wall"],
  photo_pages=[1,3], iterations=3,
  review_notes="Render vs Photos p.1 front + p.3 sign side.")

# --- county-package candidate (2026-12-29 redo, 80002412 Culver Studio): this bespoke
# script's legacy finish writes models/montana/by-gers/f6576a7b-257d-48bd-be4e-52b044282e6a/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/f6576a7b-257d-48bd-be4e-52b044282e6a/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
