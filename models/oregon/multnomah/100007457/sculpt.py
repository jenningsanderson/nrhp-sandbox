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
 {'gersId':'0b6afb9d-e996-4f83-9ba0-d6053f6965d5','version':1,
  'outline':[[-122.6643449,45.5356829],[-122.6644994,45.5356829],[-122.6644994,45.5356048],[-122.6645423,45.5356048],[-122.6645423,45.5354906],[-122.6643106,45.5354906],[-122.6643106,45.5355868],[-122.6643106,45.5356048],[-122.6643449,45.5356048],[-122.6643449,45.5356829]]},
]
footprints.use(FOOTPRINTS, name='Mt. Olivet Baptist Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100007457"; AZ=215
# SUBSTITUTE SOURCE (cache .bad): Oregon SHPO nomination PDF MP100007457 read
# via web; nomination photos NOT viewed (text describes Photographs 1-21).
# 1923 Romanesque Revival, T-plan, medium-gray brick, buff quoins/buttresses/
# surrounds, concrete daylight basement, cross-gabled parapeted roof,
# castellated NW tower w/ primary entrance, round-arched stained glass.
# Footprint T: stem N x[-7.4,4.7] y[0.1,8.8]; transept S x[-10.7,7.4] y[-12.5,0.1]
# Edges 0=N gable 1=W stem 2=transept N-W jog 3=W gable 4=S 5,6=E gable 7=jog 8=E stem
b=B(REF, wall=(0.52,0.48,0.44), roof=(0.30,0.28,0.27), trim=(0.78,0.68,0.52), accent=(0.35,0.45,0.55))
b.colors["stone"]=(0.66,0.64,0.60); b.colors["glass"]=(0.30,0.42,0.52)
b.walls(1.7, mat="stone")            # concrete daylight basement
b.walls(5.3, 1.7, mat="wall")        # gray brick
band(b,1.55,1.85,"trim",0.10)        # buff soldier-course water table
# cross gables: N-S ridge (gables N+S) + E-W transept ridge (gables E+W)
gable_prism(b,-1.35,-1.85,12.1,21.3,5.3,7.6,axis="y",over=0.25)
gable_prism(b,-1.65,-6.2,18.1,12.6,5.3,7.6,axis="x",over=0.25)
# castellated NW tower (flush in footprint) w/ entrance, bell opening
b.box("wall",-5.7,7.1,0,9.0,3.4,3.4)
b.box("trim",-5.7,7.1,8.55,8.85,3.7,3.7)
for dx in (-1.45,0,1.45):
    b.box("wall",-5.7+dx,7.1+1.6,8.85,9.45,0.65,0.35)
    b.box("wall",-5.7+dx,7.1-1.6,8.85,9.45,0.65,0.35)
    b.box("wall",-5.7+1.6,7.1+dx,8.85,9.45,0.35,0.65)
    b.box("wall",-5.7-1.6,7.1+dx,8.85,9.45,0.35,0.65)
b.box("door",-7.45,7.1,1.7,4.3,0.18,1.7)      # primary double doors west
b.box("glass",-7.45,7.1,4.3,5.1,0.18,1.5, )   # arched transom (rect approx)
b.box("accent",-7.45,7.1,6.6,8.1,0.18,1.2)    # square bell opening west
b.box("accent",-5.7,8.85,6.6,8.1,1.2,0.18)    # bell opening north
panels(b,0,1,2.4,5.0,w=1.6,arch=True)          # N large stained glass
# INDEPENDENT REVIEW fix: gable ends per text - central large stained window only,
# side bays rectangular (W north bay bricked-in = stone panel, not glass)
for gx,sgn in [(-10.82,-1),(7.52,1)]:
    b.box("trim",gx,-6.2,2.3,5.35,0.16,2.05); b.box("glass",gx+sgn*0.04,-6.2,2.4,5.2,0.16,1.8)
    b.box("glass",gx+sgn*0.04,-6.2,5.2,5.55,0.16,1.15)  # arched head approx
    b.box("stone" if sgn<0 else "glass",gx,-2.1,2.8,4.6,0.16,1.0)   # north side bay
    b.box("glass",gx,-10.3,2.8,4.6,0.16,1.0)                        # south side bay rect 1/1
b.box("glass",-7.45,7.1,5.35,6.35,0.18,0.7)   # tower narrow arched window W
panels(b,4,3,2.4,5.0,w=1.1,arch=True)          # S 3 stained glass
panels(b,1,1,2.4,5.0,w=1.2,arch=True)          # W stem nave window
panels(b,8,2,2.4,5.0,w=1.15,arch=True)          # E stem 2 windows
panels(b,2,1,2.4,5.0,w=1.1,arch=True); panels(b,7,1,2.4,5.0,w=1.1,arch=True)
for idx in (0,3,4,5): panels(b,idx,3,0.45,1.45,w=0.9)  # basement windows
# buttresses on E/W gable ends (buff)
for x,y,hh in [(-10.85,-8.35,4.2),(-10.85,-4.05,4.2),(7.55,-8.35,5.0),(7.55,-4.05,5.0)]:
    b.box("trim",x,y,0,hh,0.5,0.7)  # buff buttresses dividing gable ends into 3 bays
b.box("wall",4.5,-10.8,5.0,7.5,0.85,0.85)        # internal brick chimney SE
mats=[{"kind":"substituteNominationText","url":"http://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100007457.pdf","note":"Oregon SHPO copy; NPS cache .bad not digitized; nomination photos NOT viewed"},
 {"kind":"nrhpAsset","url":"https://npgallery.nps.gov/AssetDetail/NRIS/100007457"}]
finish(b,5.3,9.45,
 ["Substitute SHPO nomination text read: 1923 Romanesque Revival T-plan gray brick, buff trim/buttresses, concrete basement, cross-gabled parapeted roof, castellated NW tower, round-arched stained glass all facades, chimney near east end of south gable",
  "Nomination photos NOT viewed (cache .bad); form from text + T footprint only"],
 ["Photo-unverified: tower size/height, roof pitch, stained-glass colours inferred from text; parapeted gable detail simplified",
  "Render1->2: see REVIEW"],
 materials=mats, az=AZ, height_note="Overture heightM 7.6 adopted as ridge; tower 9.45 above it per text castellated tower")
