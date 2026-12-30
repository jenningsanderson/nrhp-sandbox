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
 {'gersId':'e3192cad-5c62-4e25-a444-647d284268ac','version':1,
  'outline':[[-122.686179,45.5256628],[-122.6861592,45.5251139],[-122.6853777,45.5251265],[-122.6853975,45.5256766],[-122.686179,45.5256628]]},
]
footprints.use(FOOTPRINTS, name='Meier and Frank Delivery Depot')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as th
from _oregon_finish import finish
REF="01000936"; AZ=320
# Evidence read/viewed: Meier & Frank Delivery Depot 1927, Sutton & Whitney,
# Half Modern; 4-story reinforced concrete, unpainted, full basement, flat
# built-up roof, whole 200ft-square block flush to ROW. Rusticated 1-story base
# horizontally incised to simulate stone, dentil beltcourse above 1st floor,
# unadorned pilasters between bays w/ plain capitals, plain frieze at top;
# steel-sash multi-pane pivot windows; each elevation 16 window bays flanked by
# concrete end bays; S (Everett) main entrance center, plain surround, bronze
# letters, metal canopy (west half extant, originally full), 4 roll-down garage
# doors (2 at Everett/14th SE corner); W door in northernmost bay; elevator
# penthouse + tank room on roof. Photos: pale concrete, large grid windows,
# strong horizontal base/frieze, corner garage doors.
# Footprint 62.5x62.2m square matches 200ft block; Overture h20.5 floors5
# (4 stories + penthouse). S edge idx1, E idx2, N idx3, W idx0.
# Independent review iter3: pale built-up roof (not dark), concrete
# spandrel bands between floors, solid canopy slab (photos 1/3/5).
b=B(REF, wall=(0.76,0.73,0.68), roof=(0.63,0.61,0.57), trim=(0.84,0.81,0.75),
    accent=(0.30,0.28,0.26))
b.colors.update({"conc":(0.77,0.74,0.69),"base":(0.70,0.66,0.60),
  "steel":(0.22,0.27,0.30)})
b.walls(4.8, mat="base")                       # rusticated base story
b.walls(17.2, 4.75, mat="conc")                # upper 3 stories
for h in (1.2,2.4,3.6):                        # horizontal incising, base
    band(b,h,h+0.14,"trim",0.07)
band(b,4.8,5.35,"trim",0.20)                   # dentil beltcourse
for idx,(a,c) in enumerate(b.edges()):         # dentils
    n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(44):
        tt=(k+0.5)/44; x=a[0]+(c[0]-a[0])*tt+n[0]*0.24; y=a[1]+(c[1]-a[1])*tt+n[1]*0.24
        b.box("trim",x,y,4.92,5.22,0.42,0.16,yaw=yaw)
band(b,16.15,17.25,"trim",0.16)                # plain frieze
for h in (8.55,12.35):                         # concrete spandrels between floors
    band(b,h,h+1.30,"conc",0.07)
b.flat_roof(17.2, overhang=0.12)
# 16 bays + end bays each facade: pilasters w/ capitals, steel windows x3 floors
ts=[(k+1.5)/18 for k in range(16)]
for idx in range(4):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(17):                        # pilasters between/end of bays
        tt=(k+1)/18; x=a[0]+(c[0]-a[0])*tt+n[0]*0.10; y=a[1]+(c[1]-a[1])*tt+n[1]*0.10
        b.box("trim",x,y,5.35,16.15,0.62,0.24,yaw=yaw)
        b.box("trim",x+n[0]*0.05,y+n[1]*0.05,15.55,16.15,0.95,0.32,yaw=yaw)  # capital
    for (h0,h1) in [(6.05,8.55),(9.85,12.35),(13.65,15.95)]:
        panels(b,idx,16,h0,h1,w=2.25,mat="steel",ts=ts)
    # ground floor: regular windows except S (garage/entrance) handled below
    if idx!=1:
        panels(b,idx,16,1.15,3.95,w=2.25,mat="steel",ts=ts)
# south front: entrance center + surround, canopy west half, 4 garage doors
a,c=b.edges()[1]; n,L=b.outward(a,c)
def spt(tt,off=0.0): return (a[0]+(c[0]-a[0])*tt+n[0]*off, a[1]+(c[1]-a[1])*tt+n[1]*off)
for tt in (0.06,0.135,0.80,0.905):             # roll-down garage doors
    x,y=spt(tt,0.12); b.box("accent",x,y,0.05,3.9,3.1,0.20,yaw=0.02)
    for h in (1.0,2.0,3.0): b.box("trim",x,y-0.08,h,h+0.09,3.1,0.10,yaw=0.02)
for tt in (0.24,0.33,0.42,0.60,0.69):          # remaining ground windows
    x,y=spt(tt,0.12); b.box("steel",x,y,1.15,3.95,2.25,0.18,yaw=0.02)
x,y=spt(0.5,0.16)
b.box("trim",x,y,0,4.55,3.6,0.30,yaw=0.02)     # plain door surround
b.box("door",x,y-0.10,0.05,3.55,1.9,0.20,yaw=0.02)
b.box("accent",x,y-0.12,3.85,4.25,2.9,0.14,yaw=0.02)  # bronze letter band
# metal canopy west half of Everett facade
x1,y1=spt(0.03,1.9); x2,y2=spt(0.52,1.9); x3,y3=spt(0.52,0.1); x4,y4=spt(0.03,0.1)
cxm,cym=spt(0.275,1.0)
b.box("trim",cxm,cym,4.12,4.42,30.5,2.0,yaw=0.02)   # solid canopy slab, W half
b.box("accent",(x1+x2)/2,(y1+y2)/2,3.82,4.12,30.0,0.18,yaw=0.02)
# west door northernmost bay (edge0 runs N->S, so t small = north)
panels(b,0,1,0.05,3.4,w=1.4,mat="door",ts=[1.5/18])
# roof: elevator penthouse + tank room
b.box("conc",2.0,2.0,17.2,20.5,10.0,7.5)
b.box("roof",2.0,2.0,20.5,20.75,10.6,8.1)
b.box("conc",16.0,-12.0,17.2,19.6,8.0,7.0)
b.box("roof",16.0,-12.0,19.6,19.85,8.6,7.6)
panels(b,3,4,6.05,8.55,w=2.25,mat="steel",ts=ts[::4])  # ensure N ground rhythm reads
finish(b,17.2,20.75,
 ["Text: 1927 Half Modern delivery depot, 4-story unpainted reinforced concrete, flat roof, whole block; rusticated incised 1-story base, dentil beltcourse, plain pilasters/capitals between bays, plain frieze, steel multi-pane pivot windows, 16 bays + concrete end bays each elevation; S entrance center w/ surround + bronze letters, metal canopy west half, 4 roll-down garage doors (2 SE corner), W door north bay, elevator penthouse + tank room",
  "Photos viewed: pale concrete grid facades, large steel windows, horizontal base/frieze bands, corner garage doors, entrance detail",
  "Footprint 62.5x62.2m matches 200ft-square block"],
 ["Penthouse/tank-room exact positions not documented in text/photos - placed center/SE, labelled inference",
  "Bronze lettering represented as band, not lettered; sash muntin grid simplified",
  "Render1 viewed: massing/bay rhythm/base match photo; canopy+entrance faint, penthouse oversize - canopy lightened/thickened, penthouse reduced for render2"],
 az=AZ, height_note="Overture heightM 20.5/floors 5 adopted as penthouse top; eave/frieze 17.2 for 4 stories per text")
