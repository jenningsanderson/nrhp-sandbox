# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='85000290'; AZ=95
# Fairbanks, J. Leo, House, Corvallis — bespoke manual sculpt, tranche17
# Evidence read/viewed: English Cottage/Tudor 1926, 1.5st irregular square, red rug brick veneer soldier relief rounded arches, half-timbered gable ends/dormers overhanging bays, gable+cross gable asphalt clipped eaves varying eave lines, front entry side gable arched doorway shed sweep, 9/1 sash pairs/ribbons picture bays, center ridge chimney terra cotta pots rear chimney, corbelled wall dormers shed roofs front/south/north inset, porte cochere arched. Photos front half-timber gable/brick, north porte cochere
b=B(REF,wall=(0.55, 0.34, 0.28),roof=(0.36, 0.33, 0.3),trim=(0.9, 0.85, 0.74),accent=(0.3, 0.24, 0.2))
EAVE=4.6; TOTAL=8.8; FRONT=2  # front edge outward normal [1.0, 0.04], L=7.6m
b.walls(EAVE,mat='wall')
gable_prism(b,1.19,0.18,13.02,11.53,EAVE,TOTAL,axis='x',over=0.4,yaw=1.609)  # ridge yaw 92deg, footprint extents 15.9x14.1m
panels(b,1,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 1 L=3.4m floor0
panels(b,2,2,0.85,2.55,w=1.00,arch=False,door_at=1)  # edge 2 L=7.6m floor0
panels(b,3,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 3 L=3.5m floor0
panels(b,8,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 8 L=6.7m floor0
panels(b,15,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 15 L=7.4m floor0
panels(b,17,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 17 L=2.2m floor0
panels(b,18,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 18 L=2.6m floor0
panels(b,20,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 20 L=4.4m floor0
panels(b,22,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 22 L=2.7m floor0
band(b,4.25,4.6,'trim',0.10)  # half-timber gable base approx
b.porch(FRONT,width_frac=0.34,h=3.2,depth=1.8)  # arched front entry shed approx
dormer(b,b.cx+4.6,b.cy+2.2,5.8,w=2.0,d=1.5,h=1.7,yaw=-1.57); dormer(b,b.cx,b.cy-4.8,5.8,w=1.8,d=1.4,h=1.6,yaw=3.14)  # corbelled shed dormers reseated
b.chimney(0,0,9.6); b.chimney(-4,0,8.8)  # center + rear chimneys
# Independent review fix (tranche17): half-timbered gable ends, arched entry and porte cochere were missing; added gablet, arch front and side porch run.
gablet(b,FRONT,t=0.5,w=3.0,h0=4.2,h=8.6); arch_front(b,FRONT,t=0.5,w=2.0,h0=0.2,h1=3.2); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.6,h=3.1,depth=2.2,ncols=3)
finish(b,EAVE,TOTAL,['English Cottage/Tudor 1926, 1.5st irregular square, red rug brick veneer soldier relief rounded arches, half-timbered gable ends/dormers overhanging bays, gable+cross gable asphalt clipped eaves varying eave lines, front entry side gable arched doorway shed sweep, 9/1 sash pairs/ribbons picture bays, center ridge chimney terra cotta pots rear chimney, corbelled wall dormers shed roofs front/south/north inset, porte cochere arched. Photos front half-timber gable/brick, north porte cochere', 'Queue footprint Nonem2 height None floors None score 76.5 front edge 2 extents 15.9x14.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
