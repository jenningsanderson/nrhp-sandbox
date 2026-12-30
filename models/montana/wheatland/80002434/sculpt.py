"""Graves Hotel, Harlowton (1908). Text: "three story sandstone L shaped building";
southern/eastern exposures 100ft/80ft, "ten inset double-pane windows on all
three floors"; corner "five-windowed projecting wooden bays topped by a unique
metal cupola ... flag pole"; "second floor veranda ... 150 feet ... fourteen
white Doric columns ... cement porch"; flat roof, dentil moulding, legend cornice.
Photos pp.1,3: rusticated sandstone, domed corner cupola over projecting bay,
veranda deck on white columns with banister, L inner notch at rear.
FOOTPRINT OVERSIZE verified independent review 2026-12-24: 705m2 rectangle
34.7x20.3m fills L notch; long edge 114ft vs 100ft text, short 67ft vs 80ft.
Render2: white tower cupola offset from corner, bay a detached pillar, veranda
slabs with 2 posts, no banister. Fixed: L wings carved inside footprint bounds,
corner bay+domed cupola at east corner, 7 columns/front + banister, cornice."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _batch2_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'a218b844-156f-405c-858b-d0ba19180af1','version':2,
  'outline':[[-109.8325074,46.4365485],[-109.832672,46.4366928],[-109.8330279,46.4364998],[-109.8328633,46.4363556],[-109.8325074,46.4365485]]},
]
footprints.use(FOOTPRINTS, name='Graves Hotel')
from _independent_review_helpers import *
ROOT=_REPO
REF="80002434"; EAVE=10.6; TOTAL=15.6; AZ=330
b=B(REF,wall=(0.68,0.57,0.43),roof=(0.35,0.33,0.31),trim=(0.93,0.91,0.86),accent=(0.25,0.30,0.33))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.30,0.28,0.26)
# local frame: origin east corner, s westward along SE front, t northward along NE front
U=[-0.787,-0.617]; V=[-0.626,0.783]; O=[16.0,2.2]
def P(s,t): return [O[0]+U[0]*s+V[0]*t, O[1]+U[1]*s+V[1]*t]
# L outline: south wing s0..34.7 t0..11, east wing s0..11 t0..20.3, notch carved
L=[P(0,0),P(34.7,0),P(34.7,11),P(11,11),P(11,20.3),P(0,20.3)]
b.walls(EAVE,0,pts=L)
flat_poly(b,[P(0,0),P(34.7,0),P(34.7,11),P(0,11)],EAVE+0.15)       # south wing roof
flat_poly(b,[P(0,11),P(11,11),P(11,20.3),P(0,20.3)],EAVE+0.15)     # east wing roof
b.walls(EAVE+0.55,EAVE,mat="trim",pts=L)                            # cornice/parapet band
# veranda: deck at 2nd floor, 7 white columns per front, banister, cement base
for a,c,n in [(P(1,0),P(33.7,0),[0.617,-0.787]),(P(0,1),P(0,19.3),[0.783,0.626])]:
    a2=[a[0]+n[0]*2.6,a[1]+n[1]*2.6]; c2=[c[0]+n[0]*2.6,c[1]+n[1]*2.6]
    b.quad("trim",b.P(a,3.6),b.P(c,3.6),b.P(c2,3.6),b.P(a2,3.6))       # veranda deck
    b.quad("trim",b.P(a2,3.35),b.P(c2,3.35),b.P(c2,3.6),b.P(a2,3.6))   # deck fascia
    for i in range(7):                                                  # Doric columns
        t=i/6; b.box("trim",a2[0]+(c2[0]-a2[0])*t,a2[1]+(c2[1]-a2[1])*t,0,3.5,0.34,0.34)
    rail_seg(b,a2,c2,3.6,4.75,mat="trim",posts=14)                      # banister
    b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,0.5),b.P(a2,0.5))        # cement porch
# windows: 10 bays south front, 7 east front (photo; text says ten each -- footprint
# short edge cannot carry ten), 3 floors; rear/inner faces plainer
for s_ in range(3):
    h0,h1=1.0+s_*3.4,2.7+s_*3.4
    openings(b,P(2,0),P(33,0),[(i+0.5)/10 for i in range(10)],h0,h1,w=1.0,normal=[0.617,-0.787],
             door_t=0.25 if s_==0 else None)
    openings(b,P(0,2),P(0,19),[(i+0.5)/7 for i in range(7)],h0,h1,w=1.0,normal=[0.783,0.626])
    openings(b,P(34.7,1),P(34.7,10),[0.3,0.7],h0,h1,w=0.95,normal=[-U[0],-U[1]])
    openings(b,P(12,11),P(33,11),[0.2,0.5,0.8],h0,h1,w=0.95,normal=[-V[0],-V[1]])
    openings(b,P(11,12),P(11,19),[0.3,0.7],h0,h1,w=0.95,normal=[-U[0],-U[1]])
# projecting corner bay (2nd/3rd floors) + domed metal cupola + flagpole
cb=P(-0.7,-0.7)
b.box("accent",cb[0],cb[1],3.6,10.6,3.4,3.4,yaw=math.atan2(U[1],U[0]))
for s_ in range(2):
    h0=4.6+s_*3.4
    opening(b,P(-2.2,0.6),P(0.8,-2.2),0.5,h0,h0+1.7,w=1.1,normal=[0.99,-0.08])
    opening(b,P(-2.2,0.6),P(-0.4,2.4),0.5,h0,h0+1.7,w=0.85,normal=[0.62,0.78])
    opening(b,P(0.8,-2.2),P(2.6,-0.4),0.5,h0,h0+1.7,w=0.85,normal=[0.62,-0.79])
b.box("accent",cb[0],cb[1],10.6,12.3,3.0,3.0,yaw=math.atan2(U[1],U[0]))  # cupola drum
cone(b,cb[0],cb[1],2.15,12.3,15.0,mat="accent",seg=10)                  # dome
b.box("trim",cb[0],cb[1],14.8,16.4,0.1,0.1)                              # flagpole
# arched legend sign on east roof edge (board only; lettering not modeled)
sg=P(0.4,13.5)
b.box("trim",sg[0],sg[1],10.6,13.2,0.35,3.6,yaw=math.atan2(V[1],V[0]))
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "3 stories eave 10.6m; cupola dome to 15.6m incl. flagpole base; Overture 4.84m partial, not used",
 [("sandstone walls, tan rusticated","nomination text","three story sandstone L shaped building"),
  ("flat roof, metal moulding/dentils","nomination text","flat roof is edged ... by a metal moulding, simple with dentils"),
  ("white Doric veranda columns","nomination text","fourteen white Doric columns"),
  ("metal cupola","nomination text","unique metal cupola on the roof which supports a flag pole")],
 ["FOOTPRINT OVERSIZE: 705m2 rectangle fills L notch; L carved inside footprint bounds, wing widths inferred",
  "Text ten windows each exposure vs photo/footprint: 10 south, 7 east modeled",
  "Legend lettering, dentils, fire escapes and sign not modeled; cupola dome as 10-seg cone"],
 True,"705m2 rectangle 34.7x20.3m vs L-shaped 100x80ft building; rectangle fills inner notch",
 "fixed",["L-shaped wings carved inside footprint, notch open at rear",
          "Corner bay at east corner with domed cupola and flagpole, replacing offset white tower",
          "Veranda deck on 7 columns/front with banister; cornice band; 10+7 bay fronts"],AZ)

# 2026-12-29 county-package redo (80002434 — Graves Hotel): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(Path(__file__).parent / "candidate.gltf")
