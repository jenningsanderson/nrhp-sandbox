#!/usr/bin/env python3
"""MANUAL bespoke: Franklin School (100012075), Great Falls, 820 1st Ave SW.
NPS Text/Photos PDFs return 150x90 not-digitized placeholder PNG (1965 bytes,
checked 2026-12-17). Evidence: Montana SHPO/Historic Montana text (1910
Neoclassical Revival north building, 8 classrooms/2 floors, central hallway
fanlight, full basement; 1916 three-storey southern annex in rusticated
stone+buff brick facing 2nd Ave SW, 1938-39 PWA east/west wings; complex =
two side-by-side brick buildings joined by 2nd-floor hyphen) + photographs
viewed (north building front: red brick, rusticated stone basement,
central entrance w/ flat canopy, tall arched centre window, 'FRANKLIN
SCHOOL' tablet + curved central parapet, large multi-pane classroom
windows, narrow flanking windows, stone cornice band; annex view: long
3-storey red-brick block, green metal cornice, 1-storey gabled wings).
FOOTPRINT/IDENTITY FLAG (MAJOR): Overture/OSM polygon is a single
23.5x20.2m rectangle = the 1910 NORTH building only. The 1916 annex +
1938 wings (half the listed complex) have no matched footprint and are
NOT modeled - flagged, not fabricated into this polygon. Model = north
building, front north to 1st Ave SW. Height: basement+2 tall floors,
parapet 9.6m / centre 10.1m by photo proportion; Overture 7.24m rejected
as main-block-underestimate. Local: x east, y north, footprint coords."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'ed681c7e-5c21-4cc6-8e48-80c00ed812ca','version':2,
  'outline':[[-111.3264766,47.506661],[-111.3267896,47.506662],[-111.3267896,47.506479],[-111.3264776,47.506478],[-111.3264766,47.506661]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100012075", "ed681c7e-5c21-4cc6-8e48-80c00ed812ca"
X0,X1,Y0,Y1=-11.75,11.75,-10.1,10.1
PARAPET=9.6
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    faces={"north":([X0,Y1],[X1,Y1]),"east":([X1,Y1],[X1,Y0]),
           "south":([X1,Y0],[X0,Y0]),"west":([X0,Y0],[X0,Y1])}
    for seg in faces.values():
        B.wall(seg[0],seg[1],PARAPET,"wall",0,0)
        B.strip(seg[0],seg[1],0,2.1,"trim",0.10)      # rusticated stone basement
        B.strip(seg[0],seg[1],2.1,2.35,"trim",0.16)   # water table
        B.strip(seg[0],seg[1],8.95,9.25,"trim",0.18)  # cornice band
        B.strip(seg[0],seg[1],9.25,PARAPET,"wall",0.10)
    g.quad("roof",P([X0,Y0],9.3),P([X1,Y0],9.3),P([X1,Y1],9.3),P([X0,Y1],9.3),u=6,v=5,normal=[0,1,0])
    f=faces["north"]
    def at(x): return (x-X0)/(X1-X0)
    # curved central parapet + tablet (photo): stepped approximation
    for x,w,h in [(0,4.6,10.3),(-3.1,1.6,9.95),(3.1,1.6,9.95)]:
        B.box("wall",x-w/2,x+w/2,Y1-0.35,Y1+0.12,PARAPET-0.1,h)
    B.rect(f[0],f[1],0.5,3.4,9.15,9.85,mat="trim",trim=False,mullions=0)  # name tablet, blank
    # central arched hallway window + fanlight, entrance canopy below
    B.arch(f[0],f[1],0.5,1.9,5.3,8.6)
    B.rect(f[0],f[1],0.5,1.7,4.35,5.05,mullions=1)
    B.door(f[0],f[1],0.5,w=1.7,h0=0.35,h1=2.9,double=True,transom=True)
    B.box("trim",-1.5,1.5,Y1,Y1+0.95,3.55,3.75)       # entrance canopy slab
    for x in (-1.35,1.35): B.column(x,Y1+0.8,0.35,3.55,r=0.10,square=True)
    B.steps(f[0],f[1],0.5,w=2.6,top=0.35,n=2)
    # classroom windows: large multi-pane pairs each floor, narrow flankers
    for x in (-8.6,-5.2,5.2,8.6):
        B.rect(f[0],f[1],at(x),2.5,6.0,8.55,mullions=2)
        B.rect(f[0],f[1],at(x),2.5,2.95,5.5,mullions=2)
        B.rect(f[0],f[1],at(x),1.5,0.65,1.85,mullions=1)  # basement
    for x in (-2.6,2.6):
        B.rect(f[0],f[1],at(x),0.85,6.2,8.4,mullions=0)
        B.rect(f[0],f[1],at(x),0.85,3.2,5.4,mullions=0)
    # corner quoins (rusticated stone corners in photo)
    for x in (-11.35,11.35):
        B.rect(f[0],f[1],at(x),0.7,2.35,8.95,mat="trim",trim=False,mullions=0)
    # east/west sides: 4 classroom bays/floor + basement windows
    for name in ("east","west"):
        seg=faces[name]
        for i,y in enumerate((-7.2,-2.6,2.6,7.2)):
            t=(Y1-y)/20.2 if name=="east" else (y-Y0)/20.2
            B.rect(seg[0],seg[1],t,2.3,6.0,8.55,mullions=2)
            B.rect(seg[0],seg[1],t,2.3,2.95,5.5,mullions=2)
            B.rect(seg[0],seg[1],t,1.3,0.65,1.85,mullions=1)
    # south rear (toward annex/hyphen): regular windows + centre door
    s=faces["south"]
    for x in (-8.6,-5.2,5.2,8.6):
        B.rect(s[0],s[1],at(-x),2.3,6.0,8.55,mullions=2)
        B.rect(s[0],s[1],at(-x),2.3,2.95,5.5,mullions=2)
    B.door(s[0],s[1],0.5,w=1.5,h0=0.35,h1=2.9,double=True,transom=False)
    # roof: low penthouse/vent + chimney (inferred, small)
    B.box("wall",-2.2,2.2,-1.6,1.6,9.3,10.15)
    B.chimney(8.5,-6.5,9.3,10.6,w=0.8)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Franklin School",GERS,B,
      [0.52,0.28,0.20,1],[0.34,0.33,0.31,1],[0.18,0.24,0.30,1],9.25,10.3,
      "Manual bespoke; NPS Text/Photos PDFs are not-digitized placeholder PNGs, so sculpted from Montana SHPO/Historic Montana text + photographs viewed (labelled). 1910 Neoclassical Revival north building: red brick, rusticated stone basement, arched centre window, curved central parapet, multi-pane classroom windows. MAJOR flag: footprint is north building only; 1916 annex + 1938 wings not modeled. No generator, no photo textures.",
      texture="brick")
