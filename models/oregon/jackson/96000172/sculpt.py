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
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='96000172'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st brick fire hall 50x100ft red common bond corbeled corner tower cast-concrete stringcourse, apparatus doors arched upper windows, phases 1908/1921; HELD footprint 1030m2 vs 465m2 plan, photos W/S historic
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.58, 0.34, 0.28),roof=(0.34, 0.3, 0.28),trim=(0.86, 0.82, 0.74),accent=(0.42, 0.32, 0.26))
EAVE=8.8; TOTAL=9.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=True,storefront=True,win_h=1.5)
tower_corner(b,FRONT,1,3.8,10.6,1.2,mat='wall',octagon=False)
band(b,4.4,4.75,'trim',0.14)
# Independent review (separate agent, did not sculpt): HELD confirmed: corner tower enlarged + apparatus-door/sign band per Sec7/historic photos; merged footprint held stands
band(b,4.75,5.35,'trim',0.18)
finish(b,EAVE,TOTAL,['2st brick fire hall 50x100ft red common bond corbeled corner tower cast-concrete stringcourse, apparatus doors arched upper windows, phases 1908/1921; HELD footprint 1030m2 vs 465m2 plan, photos W/S historic','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2; footprint merges adjacent volume(s), rematch/split needed',mismatch='HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2; footprint merges adjacent volume(s), rematch/split needed',az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
