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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7875038b-ce7c-4f4f-91f6-44552baa69cb','version':1,
  'outline':[[-122.6911471,45.5346886],[-122.6911498,45.5346567],[-122.6910479,45.5346584],[-122.6910479,45.5346829],[-122.6908601,45.5346885],[-122.6908601,45.5348164],[-122.6910506,45.5348164],[-122.6910506,45.534837],[-122.6911579,45.5348351],[-122.6911579,45.5348145],[-122.6912544,45.5348126],[-122.6912544,45.5347844],[-122.6912866,45.5347844],[-122.6912759,45.5347487],[-122.691292,45.5347149],[-122.6912544,45.5347129],[-122.6912517,45.5346886],[-122.6911471,45.5346886]]},
]
footprints.use(FOOTPRINTS, name="St. Patrick's Roman Catholic Church and Rectory")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="74001713"; AZ=215
# Text+photo viewed: 1891 cruciform rough-basalt church 120x65ft, ca40ft to
# ridge, dome+spire ca35ft above ridge, Ionic pilasters, tall stained
# windows, clerestory, tin hip roof/dome, pedimented gable ends, drum with
# openings, louvered round openings in 8 dome sections, cross. Rectory
# (1888, 25x50ft, 5ft south) is NOT in this footprint -> held.
b=B(REF,wall=(0.30,0.28,0.27),roof=(0.55,0.54,0.50),trim=(0.62,0.58,0.52),accent=(0.42,0.40,0.38))
b.colors["stained"]=(0.42,0.52,0.60)
b.walls(2.2,mat="accent")   # high basement
b.walls(10.2,2.1)           # basalt main block on actual cruciform footprint
band(b,9.7,10.45,"trim",0.16)  # entablature/frieze
b.gable_roof(10.4,13.0,axis=[1,0],hip=True)  # tin hipped roof, E-W ridge
# pedimented east facade + transept pediments N/S
gable_prism(b,3.0,0.4,15,20,10.4,12.8,axis="y")  # transept roofs under pediments (render1 floating)
for (mx,my,yaw,w) in [(21.9,0.7,math.pi/2,13), (3.0,-9.8,0,13),(3.0,9.9,0,13)]:
    cs,sn=math.cos(yaw),math.sin(yaw)
    p=lambda dx,h: [mx+dx*cs,h,-(my+dx*sn)]
    b.tri("trim",p(-w/2,10.4),p(w/2,10.4),p(0,13.0))
# pilasters + tall stained windows, south & north nave walls
for x in range(-6,20,4):
    for y in (-7.0,7.85):
        if -1<x<8: continue
        b.box("trim",x,y,2.2,9.7,0.65,0.3); b.box("stained",x+2,y,3.2,8.8,1.25,0.22)
for x in (0,3,6):
    for y in (-9.85,9.9): b.box("stained",x,y,3.2,8.8,1.4,0.22)
for y in (-4,0.7,5): b.box("stained",22.0,y,3.2,8.8,0.22,1.4)  # east facade
b.box("door",22.05,0.7,2.2,5.6,0.25,2.0)
# octagonal drum, dome, spire, cross (centre over crossing)
prism(b,3.0,0.4,4.6,12.4,16.2,mat="wall",n=8)
prism(b,3.0,0.4,4.85,16.2,16.7,mat="trim",n=8)
for i in range(8):
    a=2*math.pi*i/8; b.box("glass",3.0+4.52*math.cos(a),0.4+4.52*math.sin(a),13.7,15.5,0.65,0.65,yaw=-a)  # indep: drum openings inset, not protruding blocks
cone(b,3.0,0.4,4.7,16.7,20.6,mat="roof",n=8)
for i in range(8):  # indep: louvered round dome openings (text+photo3), approx small dark insets on dome
    a=2*math.pi*i/8+0.39; b.box("accent",3.0+2.95*math.cos(a),0.4+2.95*math.sin(a),18.0,18.5,0.45,0.45,yaw=-a)
for x in range(-6,20,4):  # clerestory openings aligned above nave windows (text)
    for y in (-7.0,7.85):
        if -1<x<8: continue
        b.box("stained",x+2,y,9.0,10.1,1.0,0.2)
for x in (-0.2,3.0,6.2):  # transept-end pilasters
    for y in (-9.95,10.0): b.box("trim",x,y,2.2,10.2,0.6,0.28)
for y in (-5.5,-1.5,2.5,6.5): b.box("trim",22.0,y,2.2,10.2,0.28,0.65)  # east pilasters
prism(b,3.0,0.4,0.55,20.4,21.4,mat="trim",n=8); cone(b,3.0,0.4,0.7,21.4,22.6,mat="roof",n=8)
b.box("trim",3.0,0.4,22.5,23.9,0.2,0.2); b.box("trim",3.0,0.4,23.2,23.42,1.0,0.2)
finish(b,10.4,23.7,
 ["Text: cruciform rough-basalt church ca120x65ft, ca40ft high, dome/spire ca35ft above ridge, Ionic colossal pilasters, elongated stained windows, clerestory, tin hip roof+dome, drum openings/pilasters, louvered round dome openings, pedimented gable ends, cross",
  "Photo viewed: dark stone block, light hip roof, central pediment, pilastered tall-window facades, domed/spired crossing (scaffolded in photo)",
  "Rectory in text: 1888, two-story 25x50ft, shingle siding, hipped roof, ca5ft south of church"],
 ["HELD: footprint is church only; contributing rectory absent from footprint, not fabricated at guessed offset. Portico removed 1960, not modelled."],
 held=True,held_reason="Footprint covers church only (502m2, 33.7x19.9m vs text 120x65ft church); contributing rectory (25x50ft, 5ft south) has no footprint in this GERS - rematch/add rectory footprint before publishing as complete listing",
 mismatch="church footprint plausible; rectory missing",
 az=AZ,height_note="Text ca40ft building + ca35ft dome/spire above ridge = ca22.9m; Overture heightM 16.3 is drum-scale")
