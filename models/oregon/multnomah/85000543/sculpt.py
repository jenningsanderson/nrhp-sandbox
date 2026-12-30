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
 {'gersId':'d08421d8-2bc1-415f-a8cf-31bca9b7a4f7','version':1,
  'outline':[[-122.7566236,45.5902027],[-122.756442,45.5902901],[-122.756599,45.5904515],[-122.7567687,45.5903699],[-122.7566905,45.5902896],[-122.7567026,45.5902838],[-122.7566236,45.5902027]]},
]
footprints.use(FOOTPRINTS, name="US Post Office--St. John's Station")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="85000543"; AZ=120  # render1 viewed rear; NE front/SE side photo viewpoint
# INDEPENDENT REVIEW iter3: cache nomination Text read + Photos viewed. Fixed SE=3/rear=4 Palladian, wide fanlights, terra-cotta frieze, skylights, chimney.
# SUBSTITUTE evidence (no cache Text/Photos; nomination NOT photo-reviewed):
# Oregon Heritage record (1931-33, Georgian, brick/terra cotta, 1 story,
# Stokes) + Wikipedia architecture summary + exterior photo viewed:
# rectangular single story on raised basement, symmetrical front, central
# arched entry flanked by two tall Palladian arched windows each side,
# buff/light brick, granite base+panels under windows, teal frieze band,
# terra cotta cornice/coping, flat roof behind parapet, side tall arch +
# lower rear wing, entry stairs.
b=B(REF, wall=(0.80,0.76,0.66), roof=(0.42,0.42,0.40), trim=(0.88,0.84,0.74), accent=(0.22,0.48,0.48))
b.colors["stone"]=(0.55,0.55,0.53); b.colors["glass"]=(0.14,0.22,0.20); b.colors["door"]=(0.20,0.30,0.28)
b.walls(1.15, mat="stone")                  # raised granite basement
b.walls(6.65, 1.1, mat="wall")              # buff brick, footprint-rooted
band(b,5.95,6.45,"trim",0.10)               # indep nomination: fluted terra-cotta frieze w/ carved name, not teal
band(b,6.55,7.05,"trim",0.20)               # terra cotta cornice
band(b,7.05,7.55,"trim",0.08)               # parapet coping
b.colors["roof"]=(0.60,0.59,0.55); b.flat_roof(7.15,overhang=-0.4)                           # flat roof below parapet
# front = long NE edge1: 5 bays, centre arched entry, Palladian arches
panels(b,1,5,1.95,5.15,w=2.55,arch=True,doors=(2,))  # indep photo: wide Palladian w/ sidelights+fanlight
panels(b,1,5,1.18,1.85,w=1.55,mat="stone")  # granite panels under windows
panels(b,0,3,1.95,5.15,w=2.3,arch=True)     # indep nomination: SE facade three Palladian windows
panels(b,2,4,1.95,5.15,w=2.1,arch=True)     # indep nomination: side/rear four Palladian windows
panels(b,3,1,1.95,5.15,w=2.1,arch=True)     # indep nomination: dock rear single Palladian left of dock
panels(b,5,2,2.2,4.6,w=1.2)
b.colors["brick"]=(0.62,0.42,0.34)
for sx,sy in [(0.3,0.3),(-0.3,-0.2)]: b.box("glass",b.cx+sx*8,b.cy+sy*8,7.15,7.32,2.2,1.5)  # roof skylights (text)
b.box("brick",b.cx+(b.pts[3][0]-b.cx)*0.82,b.cy+(b.pts[3][1]-b.cy)*0.82,6.6,8.6,0.9,0.9)  # brick chimney SW corner (text), inset
# entry stairs at front centre
a,c=b.edges()[1]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
for i,(off,h) in enumerate([(2.2,0.35),(1.55,0.7),(0.95,1.05)]):
    b.box("stone",mx+n[0]*off,my+n[1]*off,0,h,3.2,1.1,yaw=yaw)
MATS=[{"kind":"substituteText","label":"Oregon Heritage Site Record (cache nomination absent; NOT nomination-reviewed)","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=49413"},
 {"kind":"substituteText","label":"Wikipedia architecture summary","url":"https://en.wikipedia.org/wiki/St._Johns_Post_Office_(Portland,_Oregon)"},
 {"kind":"substitutePhoto","label":"Exterior front/side photo viewed","url":"https://trek.zone/en/united-states/places/867085/st-johns-post-office-portland"}]
finish(b,7.05,8.6,
 ["Substitute text: 1933 Georgian/Colonial Revival small post office, brick+terra cotta, 1 story, Stokes, Palladian arched windows, molded frieze/cornice",
  "Substitute photo viewed: light buff brick, raised granite base, symmetrical 5-bay arched front with centre entry+stairs, teal frieze, flat parapet roof, lower rear wing in footprint notch"],
 ["No cached nomination Text/Photos for 85000543 and NPS not fetched per instruction; substitute sources only, nomination not photo-reviewed",
  "Overture floors=2 contradicted: single story on raised basement (modelled as such); rear elevation windows inferred"],
 materials=MATS, az=AZ,
 height_note="Overture heightM 7.6 adopted as parapet top; cornice 7.05")
