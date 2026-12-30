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
 {'gersId':'51520685-5e42-4258-8bff-6401e7f56aba','version':1,
  'outline':[[-122.7092816,45.4683791],[-122.7099192,45.4683795],[-122.7099191,45.4684516],[-122.7098031,45.4684516],[-122.709803,45.4684858],[-122.709803,45.4685294],[-122.7098662,45.4685295],[-122.70997,45.4685295],[-122.70997,45.4684862],[-122.7099701,45.4684544],[-122.7099534,45.4684544],[-122.7099535,45.4683795],[-122.7105636,45.4683799],[-122.7105638,45.4681751],[-122.7103497,45.468175],[-122.7103497,45.46819],[-122.7100964,45.4681898],[-122.7100966,45.4680887],[-122.7102081,45.4680887],[-122.7102083,45.4678727],[-122.7100446,45.4678727],[-122.7100445,45.4679104],[-122.7098729,45.4679102],[-122.7098728,45.4679639],[-122.7098366,45.4679639],[-122.7098368,45.467868],[-122.7096717,45.467868],[-122.7096713,45.468155],[-122.7098224,45.4681551],[-122.7098224,45.46819],[-122.7095325,45.4681898],[-122.7095325,45.4681712],[-122.7093225,45.468171],[-122.7093226,45.468107],[-122.7094228,45.4681071],[-122.709423,45.4679032],[-122.7091454,45.4679031],[-122.7091448,45.4684152],[-122.7092815,45.4684153],[-122.7092816,45.4683791]]},
]
footprints.use(FOOTPRINTS, name='Multnomah School')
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
