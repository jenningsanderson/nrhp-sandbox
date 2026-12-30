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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b7588293-5a54-4368-9dcb-e809161f7730','version':3,
  'outline':[[-122.7130234,42.1959322],[-122.7130518,42.1959013],[-122.7132371,42.1957015],[-122.7131545,42.1956597],[-122.713119,42.1957006],[-122.7130423,42.1956595],[-122.7130355,42.1956665],[-122.7129039,42.1955975],[-122.7128361,42.1956685],[-122.7127539,42.1956252],[-122.7125416,42.1958476],[-122.7125434,42.1958486],[-122.7129071,42.1960406],[-122.7129915,42.1959525],[-122.7129992,42.1959565],[-122.7130052,42.19595],[-122.7130128,42.1959417],[-122.7130005,42.1959352],[-122.7130097,42.1959252],[-122.7130234,42.1959322]]},
]
footprints.use(FOOTPRINTS, name='Lithia Springs Hotel')
from _oregon_tranche1_helpers import panels, band
from _oregon_helpers import T
from _oregon_finish import finish
REF="78002289"; AZ=35
# Evidence (text read, photos viewed): Lithia Springs Hotel, Ashland,
# Tourtellotte & Hummel. L-plan: 9-story tower 50x50ft at corner of
# E.Main (120ft face incl. 4-story NW wing 70x40ft) and First St (82ft
# incl. 4-story SW wing); reinforced concrete curtain wall resembling
# ashlar, marble base; 2-story base w/ catenary-arch main entry flanked
# by round Romanesque arches, eagles, canopy; shaft floors 3-8 paired
# double-hung windows rhythm 2-1-3-1-2 between clustered piers, inset
# spandrels; capital 9th smaller windows 3-2-5-2-3, escutcheons between
# 8th/9th, parapet. Floor heights: 10'6+11' base, 10' tower floors.
# Footprint edge10=36.9m Main face (121ft, matches text), edge1=26.9m
# First St face; SE ballroom extension inside footprint at wing height.
b=B(REF, wall=(0.80,0.76,0.68), roof=(0.55,0.52,0.48), trim=(0.88,0.85,0.78), accent=(0.32,0.27,0.22))
b.colors["stone"]=(0.45,0.42,0.40); b.colors["glass"]=(0.22,0.28,0.32)
BASE=6.55; WING=12.3; TOP=27.9
b.walls(0.9, mat="stone")                 # marble veneer base
b.walls(WING, 0.85, mat="wall")           # whole L footprint to 4 stories
band(b, BASE-0.25, BASE+0.15, "accent", 0.14)   # base cap ledge
band(b, WING-0.35, WING+0.1, "trim", 0.16)      # wing cornice/parapet
b.flat_roof(WING, overhang=0.05)
# Main (NE, edge10) + First St (SW, edge1) arched base openings
panels(b, 10, 7, 0.4, 4.6, w=2.6, arch=True)
panels(b, 1, 5, 0.4, 4.6, w=2.4, arch=True)
panels(b, 9, 6, 0.6, 4.4, w=2.2, arch=True)     # SE side arches
# wing upper windows: THREE upper stories (floors 2-4, text/photo) over
# ground shop/base -- independent review: render2 showed only two rows,
# so the 4-story wings read as 3 stories.
for idx,cnt in ((10,11),(1,8),(9,9)):
    for fl in range(3):
        h0=5.05+fl*2.55
        panels(b, idx, cnt, h0, h0+1.45, w=1.0)
for idx,cnt in ((2,3),(6,5),(7,4),(8,3)):   # remaining wing elevations (render1 blank)
    panels(b, idx, cnt, 0.6, 4.4, w=1.8, arch=True)
    for fl in range(3): panels(b, idx, cnt, 5.05+fl*2.55, 6.5+fl*2.55, w=0.95)
# --- tower block 15.2x15.2m at Main/First corner (SE end of edge10) ---
a,c=b.edges()[10]; n,L=b.outward(a,c)
u=[(c[0]-a[0])/L,(c[1]-a[1])/L]           # NW along Main
corner=a                                   # SE corner of Main face
tcx=corner[0]+u[0]*7.6-n[0]*7.6; tcy=corner[1]+u[1]*7.6-n[1]*7.6
udeg=math.degrees(math.atan2(u[1],u[0]))
t=T(b, tcx, tcy, udeg)                     # +u NW, +v NE (Main face +v)
t.walls(0,0,15.2,15.2,TOP,h0=WING-0.1,mat="wall")
t.slab(0,0,15.9,15.9,TOP+0.55,mat="trim",thick=0.55)      # parapet cap
t.box(0,0,TOP+0.4,TOP+1.6,4.6,4.6,mat="wall")               # stepped crown centre
for du in (-6.5,6.5):                                     # flagpoles (text)
    p=t.pt(du,6.5); b.box("accent",p[0],p[1],TOP,TOP+3.2,0.09,0.09)
# clustered piers on Main (+v) and SE (+u is NW end; -u is SE face) faces
for face in ("+v","-u","+u","-v"):
    for k in range(7):
        off=-7.6+15.2*k/6
        if face=="+v": t.box(off,7.68,WING,TOP,0.55,0.22,mat="accent")
        elif face=="-v": t.box(off,-7.68,WING,TOP,0.55,0.22,mat="accent")
        elif face=="-u": t.box(-7.68,off,WING,TOP,0.22,0.55,mat="accent")
        else: t.box(7.68,off,WING,TOP,0.22,0.55,mat="accent")
# shaft floors 3-8 (above wing roof: floors 5-8 visible + 3-4 on tower faces
# already wing windows; add tower rows 13.1..25.3) rhythm pairs, 8th arched
# grouped rhythm 2-1-3-1-2 (text), not 9 evenly spaced (indep. review)
SHAFT=[-6.2,-5.0,-2.7,-0.95,0.0,0.95,2.7,5.0,6.2]
for fl in range(4):
    h0=13.15+fl*3.05
    for off in SHAFT:
        t.panel(off,7.6,0,1,h0,h0+1.85,w=0.85,arch=(fl==3))
        t.panel(-7.6,off,-1,0,h0,h0+1.85,w=0.85,arch=(fl==3))
# capital 9th: smaller, denser windows + escutcheon band below
t.box(0,7.7,25.35,25.85,15.4,0.18,mat="trim"); t.box(-7.7,0,25.35,25.85,0.18,15.4,mat="trim")
# capital rhythm 3-2-5-2-3 = 15 smaller windows (text)
CAP=[-6.4,-5.6,-4.8,-3.1,-2.3,-1.15,-0.58,0.0,0.58,1.15,2.3,3.1,4.8,5.6,6.4]
for off in CAP:
    t.panel(off,7.6,0,1,26.15,27.45,w=0.48)
    t.panel(-7.6,off,-1,0,26.15,27.45,w=0.48)
# parapet ring walls so crown does not read hollow/open (photo: shaped
# parapet with piers continuing to cap); centre step kept behind it
t.box(0,7.45,TOP,TOP+0.85,15.2,0.35,mat="wall"); t.box(0,-7.45,TOP,TOP+0.85,15.2,0.35,mat="wall")
t.box(7.45,0,TOP,TOP+0.85,0.35,15.2,mat="wall"); t.box(-7.45,0,TOP,TOP+0.85,0.35,15.2,mat="wall")
t.box(0,7.45,TOP+0.85,TOP+1.55,4.8,0.35,mat="wall")   # raised centre, Main face
t.box(-7.45,0,TOP+0.85,TOP+1.55,0.35,4.8,mat="wall")  # raised centre, SE face
# main entry canopy + eagles on Main face at tower centre (photo)
ex=corner[0]+u[0]*7.6+n[0]*0.9; ey=corner[1]+u[1]*7.6+n[1]*0.9
yaw=math.atan2(u[1],u[0])
b.box("accent",ex,ey,3.1,3.35,6.5,1.8,yaw=yaw)
for s in (-1,1):
    px=corner[0]+u[0]*(7.6+s*3.4)+n[0]*0.45; py=corner[1]+u[1]*(7.6+s*3.4)+n[1]*0.45
    b.box("accent",px,py,4.6,6.3,0.8,0.7,yaw=yaw)   # cast-concrete eagles, abstracted
finish(b, WING, TOP+1.75,
 ["Text: L-plan, 9-story 50x50ft tower at corner, 4-story NW wing 70x40 + SW wing, Main face 120ft/First 82ft; concrete ashlar curtain wall, marble base; 2-story base, catenary entry arch flanked by round arches, eagles, canopy; shaft 3-8 paired windows 2-1-3-1-2 between clustered piers; capital 9th smaller windows, escutcheons, parapet, flagpoles; floor heights 10.5/11/10ft",
  "Photos viewed: pale concrete tower, dark pier verticals, arched base, canopy+eagles, fire escape on side, 4-story wings with arched ground floor"],
 ["Overture heightM 9.27 rejected (9 stories); total 29.65m from text floor heights+parapet/crown",
  "Footprint includes SE ballroom extension, modelled at wing height (labelled); tower placed at SE end of Main edge per 50ft tower+70ft wing=120ft face",
  "Fire escape omitted (later addition, photo-era); eagles abstracted as accent blocks"],
 az=AZ, height_note="Text floor heights sum to ~27.9m + parapet; Overture 9.27 rejected")
