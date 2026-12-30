"""H. Earl Clack House, Havre. Text: Georgian Revival, L-shaped, "one story
enclosed porch attached to the south gable end" with balustraded balcony;
"porticoed entry ... gable roof supported by two fluted wooden Doric columns",
fanlight, sidelights, 5 steps; four 12/12 first floor main facade, identical
second, pair 6/6 above entrance; shouldered brick chimneys both gable ends,
quarter-round attic windows; rear flat-roof garage wing; shingled roof, returned
eaves. Photos: SE main facade+portico, S sunroom+balcony+quarter-rounds, SW rear
garage wing. Footprint 240m2 rectangle 17.4x13.8m, main facade east edge3.
Independent review 2026-12-24: render2 one roof over full 17.4m depth (shallow
slope over facade), garage wing not separated, portico a slab, sunroom balcony a
solid slab. Fixed: main mass east portion with steeper gable, rear garage wing
lower flat roof, portico pediment+columns+steps, balcony balustrade."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _batch2_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'b5740f18-dac2-42f4-a241-775db415500a','version':2,
  'outline':[[-109.6803287,48.5484949],[-109.6805637,48.5485132],[-109.6805857,48.5483893],[-109.6803507,48.548371],[-109.6803287,48.5484949]]},
]
footprints.use(FOOTPRINTS, name='Clack, H. Earl, House')
from _independent_review_helpers import *
ROOT=_REPO
REF="85003385"; EAVE=6.5; TOTAL=9.8; AZ=45
b=B(REF,wall=(0.45,0.26,0.20),roof=(0.30,0.28,0.27),trim=(0.94,0.92,0.88),accent=(0.50,0.30,0.22))
b.colors['brick']=(0.50,0.29,0.22); b.colors['roof2']=(0.26,0.24,0.23)
b.walls(0.6,0,mat="stone"); b.walls(6.0,0.6)                 # garage-wing height over rectangle
b.box("wall",1.6,-1.15,6.0,6.5,10.6,13.9,yaw=0.115)          # main block upper, east portion
gable(b,1.6,-1.15,[0.115,1],13.9,10.6,6.5,9.8,overhang=0.4) # ridge N-S, gables N/S
b.box("roof",-7.6,-0.2,6.0,6.35,6.4,13.6,yaw=0.115)         # rear garage wing flat roof
# main facade east: 4 windows + door first, 4 + pair above door second, basement
fa,fc=[6.0,-9.0],[7.6,4.7]
openings(b,fa,fc,[0.12,0.31,0.69,0.88],1.1,2.9,w=1.05,normal=[1,0])
openings(b,fa,fc,[0.12,0.31,0.69,0.88],4.0,5.8,w=1.05,normal=[1,0])
openings(b,fa,fc,[0.465,0.535],4.0,5.8,w=0.55,normal=[1,0])
openings(b,fa,fc,[0.15,0.38,0.62,0.85],0.12,0.55,w=0.7,normal=[1,0])
opening(b,fa,fc,0.5,0.6,3.1,w=1.15,mat="door",normal=[1,0])
# portico: pediment gable, 2 Doric columns + pilasters, steps
pc=[6.8,-2.15]
for dy in [-1.25,1.25]:
    b.box("trim",pc[0]+1.55,pc[1]+dy,0.6,3.55,0.34,0.34)
    b.box("trim",pc[0]+0.15,pc[1]+dy,0.6,3.55,0.3,0.3)
gable(b,pc[0]+0.85,pc[1],[1,0],2.1,3.4,3.55,4.45,mat="roof",gable_mat="trim",overhang=0.18)
steps(b,pc[0]+1.7,pc[1],[1,0],width=2.2,top_h=0.6,n=4)
# south sunroom + balustraded balcony
b.box("wall",-0.6,-9.35,0,3.2,6.6,2.0,yaw=0.115)
openings(b,[-3.8,-10.15],[2.6,-9.4],[0.2,0.5,0.8],1.0,2.7,w=1.0,normal=[0,-1])
b.box("trim",-0.6,-9.35,3.2,3.38,6.9,2.3,yaw=0.115)
rail_seg(b,[-4.0,-10.35],[2.8,-9.55],3.38,4.3,mat="trim",posts=10)
# gable ends: windows, quarter-round attic lights, shouldered chimneys
for a,c,n,cy in [([7.6,4.7],[-9.7,6.7],[0,1],5.9),([-11.4,-7.0],[6.0,-9.0],[0,-1],-8.2)]:
    openings(b,a,c,[0.22,0.42,0.62],4.0,5.8,w=0.95,normal=n)
    openings(b,a,c,[0.3,0.55],1.1,2.9,w=0.95,normal=n)
openings(b,[-1.5,-8.6],[2.5,-9.05],[0.28,0.72],7.3,8.15,w=0.6,normal=[0,-1])  # S quarter-rounds
openings(b,[-1.0,6.35],[3.0,5.9],[0.28,0.72],7.3,8.15,w=0.6,normal=[0,1])     # N quarter-rounds
b.box("brick",0.85,5.55,6.5,10.7,1.15,1.15); b.box("brick",0.35,-7.85,6.5,10.7,1.15,1.15)
# rear facade windows
openings(b,[-9.7,6.7],[-11.4,-7.0],[0.2,0.4,0.6,0.8],4.0,5.8,w=0.95,normal=[-1,0])
openings(b,[-9.7,6.7],[-11.4,-7.0],[0.3,0.7],1.1,2.9,w=0.95,normal=[-1,0])
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "2 stories + attic gable eave 6.5m ridge 9.8m; garage wing flat roof 6.35m; Overture 4.51m partial, not used",
 [("brick walls, dark red-brown","nomination text","enclosed brick porch"),
  ("shingled roof","nomination text","The shingled roof features a decorative wooden cornice, returned eaves"),
  ("white Doric portico/balcony trim","nomination text","two fluted, wooden Doric columns")],
 ["Rectangle footprint simplifies L plan; main/garage/sunroom masses separated within it, split inferred",
  "Balustrade as rail+posts; fanlight tracery and quarter-round shape simplified to small lights",
  "Detached garage and fence not in footprint, not modeled"],
 False,"240m2 rectangle plausible for main house + rear garage wing + sunroom; L notch simplified, no oversize evidence",
 "fixed",["Main gable mass separated from lower flat-roof rear garage wing",
          "Portico pediment on Doric columns with steps; 5-bay facade with pair above door",
          "Sunroom with balustraded balcony; shouldered gable chimneys and quarter-round lights"],AZ)
# own model for county_package legacy lookup (finish writes by-gers/<gers>/model.gltf)
Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/'models/montana/by-gers'/record(REF)['match']['gers']/'model.gltf').read_bytes())
