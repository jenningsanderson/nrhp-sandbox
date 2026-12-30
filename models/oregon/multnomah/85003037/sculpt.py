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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'dd2e003c-a776-43d0-9d68-c7fe33dba0db','version':1,
  'outline':[[-122.6787407,45.5207259],[-122.678355,45.520622],[-122.6782165,45.5208741],[-122.6784414,45.5209348],[-122.6786022,45.5209781],[-122.6787407,45.5207259]]},
]
footprints.use(FOOTPRINTS, name='Imperial Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="85003037"; AZ=320
# Text+photos: 1894 Richardsonian Romanesque/Sullivanesque, 6 stories+mezzanine,
# 100x100ft parcel NE corner Broadway/Washington. Rock-faced blue-sandstone base
# (1st, carried to 3rd sills at corner pavilions), red pressed brick above,
# A-B-B-B-A central bays S/W, paired windows, semicircular 5th-floor tops,
# attic story, modillioned sheet-metal cornice+frieze, brick parapet w/ corner
# chimney-like projections, arched main entry S east-of-centre, fire escapes S/W.
# Photos: dark red brick, stone base 2 levels at corners, arched top tier.
b=B(REF, wall=(0.48,0.24,0.18), roof=(0.30,0.27,0.25), trim=(0.62,0.38,0.30), accent=(0.20,0.20,0.22))
b.colors["stone"]=(0.38,0.40,0.44); b.colors["glass"]=(0.14,0.18,0.22)
# INDEPENDENT REVIEW fix: text/photo stone base is 1st floor only across the
# facade, carried to 3rd-floor sills ONLY at corner pavilions (was full-width
# 2-storey stone band); S/W rhythm is pavilion(3)+A-B-B-B-A(paired)+pavilion(3).
b.walls(4.15, mat="stone")
b.walls(21.4, 4.15, mat="wall")      # red brick from 2nd floor up
for idx in (0,4):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.075,0.925):          # stone corner pavilions to 3rd sills
        x=a[0]+(c[0]-a[0])*t+n[0]*0.10; y=a[1]+(c[1]-a[1])*t+n[1]*0.10
        b.box("stone",x,y,4.15,7.4,L*0.15,0.32,yaw=yaw)
band(b,4.15,4.55,"stone",0.16)       # dentilated course over storefront
band(b,7.4,7.75,"trim",0.12)
band(b,18.55,19.0,"trim",0.14)       # frieze below attic/cornice zone
band(b,20.9,21.65,"accent",0.30)     # modillioned sheet-metal cornice
b.flat_roof(21.65)
# bays: S edge0 + W edge4 are street facades (7 bays), E1/N2-3 plainer
def row14(idx,h0,h1,w=0.85,arch=False):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(14):
        t=(k+0.5)/14; x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        b.box("trim",x+n[0]*0.05,y+n[1]*0.05,h0-0.09,h1+0.09,w+0.2,0.14,yaw=yaw)
        b.box("glass",x+n[0]*0.10,y+n[1]*0.10,h0,h1,w,0.14,yaw=yaw)
        if arch:
            b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.42,w*0.72,0.16,yaw=yaw)
            b.box("glass",x+n[0]*0.11,y+n[1]*0.11,h1,h1+0.32,w*0.54,0.16,yaw=yaw)
for idx in (0,4):
    panels(b,idx,9,0.35,3.7,w=2.0)  # storefronts
    row14(idx,4.95,7.15); row14(idx,8.35,10.55); row14(idx,11.75,13.95)
    row14(idx,15.0,17.4,arch=True); row14(idx,19.25,20.55,w=0.7,arch=True)
for idx,n in [(1,7),(2,5),(3,4)]:
    panels(b,idx,n,0.35,3.7,w=2.0)                    # storefronts
    panels(b,idx,n,4.95,7.15,w=1.15)                  # 2nd
    panels(b,idx,n,8.35,10.55,w=1.15)                 # 3rd
    panels(b,idx,n,11.75,13.95,w=1.15)                # 4th
    panels(b,idx,n,15.0,17.7,w=1.25,arch=True)        # 5th semicircular tops
    panels(b,idx,n,19.25,20.65,w=0.95,arch=True)      # attic
# corner pavilion pilasters + parapet chimney projections (S/W corners + all)
for (x,y) in b.pts:
    b.box("wall",x,y,7.4,21.4,1.15,1.15)
    b.box("wall",x*0.96,y*0.96,21.6,23.0,0.95,0.95)
# arched main entrance S (edge0, east of centre) + W entry northernmost bay
panels(b,0,9,0.05,3.9,w=1.9,arch=True,doors={5})
panels(b,4,9,0.05,3.9,w=1.7,arch=True,doors={6})
# fire escapes S + W: dark stacked platforms (photo/text)
for idx,t in [(0,0.30),(4,0.62)]:
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    x=a[0]+(c[0]-a[0])*t+n[0]*0.85; y=a[1]+(c[1]-a[1])*t+n[1]*0.85
    for h in (7.8,11.2,14.6,18.0):
        b.box("accent",x,y,h,h+0.14,3.4,1.5,yaw=yaw)
        b.box("accent",x+n[0]*0.7,y+n[1]*0.7,h+0.14,h+1.0,3.4,0.08,yaw=yaw)
finish(b,21.65,23.0,
 ["Text: 6-story+mezzanine 1894 Richardsonian Romanesque hotel, 100x100ft; rock-faced blue-sandstone base, red pressed brick, corner pavilions, A-B-B-B-A bays, semicircular 5th tops, attic, modillioned cornice, parapet corner projections, fire escapes S/W",
  "Photos viewed: S/W elevations + NE corner, stone 2-level corner base, arched 5th/attic tiers, storefront base"],
 ["Overture heightM 48.0/7 floors rejected as incompatible with 6-story text+photos; heights estimated from story count (labelled)",
  "Terra-cotta ornament/pellet moulding simplified to trim bands+pavilion pilasters; altered storefronts shown as generic bays"],
 az=AZ,height_note="6 stories+attic from text; Overture 48m rejected, eave 21.65/parapet 23.0 estimated")
