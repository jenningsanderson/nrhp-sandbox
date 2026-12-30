#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000520 Sovereign Hotel, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 9st Georgian Sovereign Hotel, tapestry brick/peach terra cotta east/north, reverse-L light court, masonry base, cornice; historic photo east/north
# Footprint-rooted on Overture GERS 9f52d479-304b-493c-859c-3b4ad3d3eeb0 (queue area 501 m2, height 28.0, floors 9, score 65.0). Front edge 7 (E, 20.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9f52d479-304b-493c-859c-3b4ad3d3eeb0','version':1,
  'outline':[[-122.6816256,45.5159849],[-122.6819946,45.5160831],[-122.6820275,45.5160224],[-122.6820575,45.5159671],[-122.6818248,45.5159052],[-122.6818552,45.5158491],[-122.6817867,45.5158308],[-122.6817188,45.5158128],[-122.6816256,45.5159849]]},
]
footprints.use(FOOTPRINTS, name='Sovereign Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000520'; AZ=90; EAVE=26.0; TOTAL=28.0; FRONT=7
b=B(REF,wall=(0.62, 0.45, 0.36),roof=(0.42, 0.38, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,9,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor0
panels(b,0,9,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor1
panels(b,0,9,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor2
panels(b,0,9,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor3
panels(b,0,9,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor4
panels(b,0,9,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor5
panels(b,0,9,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor6
panels(b,0,9,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor7
panels(b,0,9,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 0 L=30.8m floor8
panels(b,1,2,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor0
panels(b,1,2,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor1
panels(b,1,2,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor2
panels(b,1,2,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor3
panels(b,1,2,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor4
panels(b,1,2,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor5
panels(b,1,2,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor6
panels(b,1,2,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor7
panels(b,1,2,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 1 L=7.2m floor8
panels(b,2,2,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor0
panels(b,2,2,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor1
panels(b,2,2,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor2
panels(b,2,2,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor3
panels(b,2,2,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor4
panels(b,2,2,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor5
panels(b,2,2,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor6
panels(b,2,2,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor7
panels(b,2,2,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor8
panels(b,3,6,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor0
panels(b,3,6,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor1
panels(b,3,6,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor2
panels(b,3,6,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor3
panels(b,3,6,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor4
panels(b,3,6,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor5
panels(b,3,6,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor6
panels(b,3,6,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor7
panels(b,3,6,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 3 L=19.4m floor8
panels(b,4,2,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor0
panels(b,4,2,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor1
panels(b,4,2,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor2
panels(b,4,2,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor3
panels(b,4,2,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor4
panels(b,4,2,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor5
panels(b,4,2,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor6
panels(b,4,2,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor7
panels(b,4,2,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 4 L=6.6m floor8
panels(b,5,2,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor0
panels(b,5,2,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor1
panels(b,5,2,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor2
panels(b,5,2,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor3
panels(b,5,2,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor4
panels(b,5,2,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor5
panels(b,5,2,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor6
panels(b,5,2,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor7
panels(b,5,2,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 5 L=5.7m floor8
panels(b,6,2,0.85,2.53,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor0
panels(b,6,2,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor1
panels(b,6,2,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor2
panels(b,6,2,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor3
panels(b,6,2,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor4
panels(b,6,2,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor5
panels(b,6,2,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor6
panels(b,6,2,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor7
panels(b,6,2,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor8
panels(b,7,6,0.85,2.53,w=1.35,arch=False,door_at=3)  # edge 7 L=20.4m floor0
panels(b,7,6,3.74,5.41,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor1
panels(b,7,6,6.63,8.30,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor2
panels(b,7,6,9.52,11.19,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor3
panels(b,7,6,12.41,14.08,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor4
panels(b,7,6,15.29,16.97,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor5
panels(b,7,6,18.18,19.86,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor6
panels(b,7,6,21.07,22.75,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor7
panels(b,7,6,23.96,25.64,w=0.95,arch=False,door_at=None)  # edge 7 L=20.4m floor8
# render1 fix: base/cornice bands absent; belt bands and storefront added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,25.45,25.88,'trim',0.20)
band2(b,2.71,3.07,'accent',0.16)
# reviewer: floating awning removed
# Independent reviewer fix (tranche25, separate agent): azimuth to east/north corner, masonry base + entablature/parapet bands, floating awning removed
band2(b,5.60,6.10,'trim',0.18)  # reviewer: terra-cotta base through 2nd story
band2(b,24.70,26.05,'trim',0.20)  # reviewer: entablature/parapet
finish(b,EAVE,TOTAL,['9st Georgian Sovereign Hotel, tapestry brick/peach terra cotta east/north, reverse-L light court, masonry base, cornice; historic photo east/north','Queue footprint 501m2 height 28.0 floors 9 score 65.0 front edge 7 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
