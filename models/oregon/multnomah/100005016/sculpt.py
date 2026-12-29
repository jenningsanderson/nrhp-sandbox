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
from _oregon_builder import B
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100005016"; AZ=215
# SUBSTITUTE SOURCE (cache .bad): Oregon SHPO nomination SG100005016 read via
# web; nomination photos NOT viewed. 1923 Spanish Colonial Revival 1-story
# stucco, multilight steel-sash, red clay-tile shed roof at perimeter, central
# block hipped tile roof + entry surround, 1925 gyms flat roof, 1929 east
# addition 10 bays. Complex: 7 contributing incl 6 portable classrooms west;
# matched footprint = main school only (flagged, not held).
b=B(REF, wall=(0.86,0.79,0.66), roof=(0.62,0.30,0.20), trim=(0.92,0.87,0.76), accent=(0.58,0.55,0.50))
b.walls(4.5, mat="wall")             # stucco 1 story
band(b,4.25,5.15,"roof",0.85)       # INDEPENDENT REVIEW: clay-tile shed perimeter, wider band
b.flat_roof(5.1,mat="accent",overhang=0.0)  # flat membrane interior roof
# broad multilight windows on long edges
for idx,count in [(12,3),(35,3),(26,4),(18,3),(29,3),(15,3),(22,2),(25,2)]:
    panels(b,idx,count,1.15,3.75,w=2.7)
panels(b,11,4,1.15,3.75,w=5.2)   # N west wing: 4 bays, broad multilight groups (text)
panels(b,0,5,1.15,3.75,w=5.0)    # N east wing 4 bays + 1929 north wall
panels(b,36,10,1.15,3.75,w=3.4)  # E elevation: 10 equal bays (text)
for idx,count in [(13,2),(17,1),(19,2),(21,2),(31,2),(33,1),(37,1)]:
    panels(b,idx,count,1.3,3.5,w=1.8)
# central north block: hipped tile roof over north protrusion + entry
hip_prism(b,-5.7,27.3,13.5,16.5,5.0,6.2,over=0.4)
b.box("trim",-5.7,35.85,0,4.4,7.5,0.35)       # stucco entry surround
panels(b,6,3,0.05,3.3,w=1.25,doors={0,1,2})   # triple entry doors north
b.box("trim",-5.7,35.95,3.55,4.25,6.0,0.25)   # MULTNOMAH SCHOOL panel (blank)
# east entry (1929, 2nd bay from north on east edge36) approx doors
# skylights along centre (text: six)
for x in (-38,-24,-10,4,18,32):
    b.box("glass",x,8,5.15,5.45,1.8,1.2)
mats=[{"kind":"substituteNominationText","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100005016.pdf","note":"Oregon SHPO copy; NPS cache .bad not digitized; nomination photos NOT viewed"},
 {"kind":"nrhpAsset","url":"https://npgallery.nps.gov/AssetDetail/NRIS/100005016"}]
finish(b,4.5,6.2,
 ["Substitute SHPO nomination text read: 1923 Spanish Colonial Revival 1-story stucco, multilight steel-sash, red clay-tile shed perimeter, central hipped tile block+entry, 1929 east addition, flat gym roofs, skylights",
  "Nomination photos NOT viewed (cache .bad); complex of 7 contributing - matched footprint is main school only, 6 portable classrooms west not in footprint/model"],
 ["Photo-unverified colours/pitch; tile shed roof as band, central block position from footprint protrusion; portable classrooms + pottery shed + steel shed not modelled",
  "Render1->2: see REVIEW"],
 materials=mats, az=AZ, height_note="Overture heightM 6.2 adopted as central hip top; eave 4.5 one story")
