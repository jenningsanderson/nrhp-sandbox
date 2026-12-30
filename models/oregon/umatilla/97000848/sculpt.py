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
 {'gersId':'cba8aed0-6178-4f82-bf73-a389b8c213fb','version':3,
  'outline':[[-118.7883771,45.6745645],[-118.7884026,45.6746226],[-118.7887728,45.6746161],[-118.7887741,45.6746236],[-118.7887969,45.6746292],[-118.7888653,45.6746001],[-118.7888693,45.6745758],[-118.7887258,45.6744399],[-118.7887258,45.6744324],[-118.7886373,45.6744244],[-118.788636,45.674431],[-118.7884315,45.6744999],[-118.7884328,45.6745069],[-118.7883912,45.6745182],[-118.7883818,45.6745331],[-118.7883778,45.6745467],[-118.7883771,45.6745645]]},
]
footprints.use(FOOTPRINTS, name='Umatilla County Library')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="97000848"; AZ=-115  # render1 viewed NE rear; west portico/south wing photo viewpoint
# INDEPENDENT REVIEW iter3: cache nomination Text read + Photos viewed. Fixed portico 24ft wide + central arch/paired pilasters, low roof, tall 5/wing windows, chimneys.
# SUBSTITUTE evidence (no cache Text/Photos; nomination NOT photo-reviewed):
# Oregon Encyclopedia read: 1916 Carnegie library, Italian Renaissance,
# Folger Johnson, triangular lot, V-shaped plan two wings, monumental
# pedimented portico at wing intersection (Pazzi Chapel), Ionic columns/
# pilasters, five large arched windows per wing, rounded reading room,
# clay tile roof, stucco, classical entablature, corbelled cornice.
# Photo viewed: pale yellow stucco, tan basement, green tile low gable roof
# deep eaves+brackets, red-trim arched windows, white portico w/ round Ionic
# columns, arch + pediment gable over entry, wide entry stairs.
b=B(REF, wall=(0.90,0.84,0.64), roof=(0.26,0.46,0.36), trim=(0.58,0.27,0.22), accent=(0.18,0.34,0.28))
b.colors["stone"]=(0.96,0.95,0.92); b.colors["glass"]=(0.30,0.24,0.20); b.colors["door"]=(0.25,0.18,0.14); b.colors["brick"]=(0.72,0.58,0.42)
b.walls(1.95, mat="brick")                  # tan basement story
b.walls(6.05, 1.9, mat="wall")              # stucco, V footprint-rooted
band(b,5.55,6.05,"stone",0.14)              # entablature
band(b,6.05,6.35,"accent",0.30)             # deep green cornice/eaves
b.gable_roof(6.35,7.55,axis=[1,0],hip=True) # indep: LOW-pitched gable (text/photo), render2 roof dominated
# five arched windows per wing (text/photo): north edge1, SE edge10, SW edge6
panels(b,1,5,2.35,5.45,w=1.65,arch=True)  # indep: tall fanlight windows almost to cornice, five/wing
panels(b,10,5,2.35,5.45,w=1.65,arch=True)
panels(b,6,3,2.65,5.35,w=1.4,arch=True)
panels(b,0,1,2.65,5.35,w=1.4,arch=True)     # rounded east reading room
panels(b,13,1,2.65,5.35,w=1.3,arch=True)
panels(b,1,4,0.55,1.55,w=1.1)               # basement windows
panels(b,10,4,0.55,1.55,w=1.1)
# pedimented portico at west apex (wing intersection), facing west
# indep nomination: portico ~24ft=7.3m wide (was 12.6), central arch, Ionic columns + paired pilasters
for y in (3.4,7.6):
    prism(b,-23.6,y,0.42,1.95,5.55,mat="stone",n=12)
    b.box("stone",-23.6,y,5.55,5.85,0.9,0.9)
for y in (2.0,2.7,8.3,9.0):
    b.box("stone",-22.8,y,1.95,5.85,0.55,0.55)         # paired pilasters
b.box("stone",-23.0,5.5,5.85,6.35,1.6,7.6)             # portico entablature
b.tri("stone",[-23.8,6.35,-9.3],[-23.8,6.35,-1.7],[-23.8,8.35,-5.5])  # pediment
b.quad("roof",[-23.8,6.35,-9.3],[-23.8,8.35,-5.5],[-17.5,7.9,-5.5],[-17.5,6.6,-9.3])
b.quad("roof",[-23.8,6.35,-1.7],[-17.5,6.6,-1.7],[-17.5,7.9,-5.5],[-23.8,8.35,-5.5])
b.box("door",-22.4,5.5,1.95,4.6,0.35,2.6)              # recessed entry under arch
b.box("trim",-22.55,5.5,4.6,5.85,0.3,3.4)              # central arch head w/ keystone zone
b.box("stone",-22.6,5.5,5.7,6.1,0.35,0.7)              # keystone
for dx,dy in [(8,6),(-6,8),(12,-2)]: b.box("brick",b.cx+dx,b.cy+dy,6.8,8.6,0.9,0.9)  # three chimneys (text), footprint-rooted
for i,(x,h) in enumerate([(-26.6,0.45),(-25.7,0.95),(-24.9,1.45)]):
    b.box("brick",x,5.5,0,h,1.0,6.2)                   # entry stairs
MATS=[{"kind":"substituteText","label":"Oregon Encyclopedia (cache nomination absent; NOT nomination-reviewed)","url":"https://www.oregonencyclopedia.org/articles/umatilla-county-library/"},
 {"kind":"substituteText","label":"Oregon Heritage Site Record","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=38235"},
 {"kind":"substitutePhoto","label":"Exterior portico/wings photo viewed","url":"https://trek.zone/en/united-states/places/370360/pendleton-center-for-the-arts"}]
finish(b,6.35,8.6,
 ["Substitute text: 1916 Italian Renaissance Carnegie library, V-plan two wings on triangular lot, pedimented Ionic portico at intersection, five arched windows per wing, rounded reading room, clay tile roof, stucco, entablature/corbelled cornice",
  "Substitute photo viewed: pale yellow stucco, tan basement, green tile low gable deep eaves, red-trim arches, white Ionic portico+pediment, entry stairs"],
 ["No cached nomination Text/Photos for 97000848 and NPS not fetched per instruction; substitute sources only, nomination not photo-reviewed",
  "Overture heightM 3.11 contradicted by photo (tall single story+basement+roof); eave 6.35/ridge 8.75 estimated",
  "Roof over solid V/stack-room footprint simplified to low hip-gable; portico projects west of footprint per photo"],
 materials=MATS, az=AZ,
 height_note="Overture heightM 3.11 rejected vs nomination/photo; eave 6.35 ridge 7.55 pediment 8.35 estimated")
