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
 {'gersId':'e2b21f4a-b431-4852-bbb6-90aafb873712','version':1,
  'outline':[[-123.8039593,45.4217417],[-123.8065857,45.4195066],[-123.8056759,45.4189644],[-123.802998,45.4212176],[-123.8034709,45.4214807],[-123.8039593,45.4217417]]},
]
footprints.use(FOOTPRINTS, name='US Naval Air Station Dirigible Hangar B')
from _oregon_tranche1_helpers import *
from _oregon_helpers import T
from _oregon_finish import finish
REF="89000201"; AZ=75  # render1 end-on; show SE shell length + NE doors like photo
# INDEPENDENT REVIEW iter3: cache nomination Text read + Photos viewed (construction views). Fixed height 175.32ft incl monitor, width 296.5ft, galvanized roof.
# SUBSTITUTE evidence (no cache Text/Photos; nomination NOT photo-reviewed):
# SAH Archipedia read: 1942-43 wooden clear-span hangar 1072x296ft, 192ft,
# 51 catenary arch trusses, end hollow pocket enclosures, six 30-ton sliding
# doors, opening 120ft high x 220ft wide. Photo viewed: rust-red corrugated
# arched shell, grey end doors (6 panels), protruding horizontal pocket beam
# + side pillars at door head, shallow arch above doors, low white annex
# strip with windows along side base, ridge monitor.
b=B(REF, wall=(0.58,0.60,0.61), roof=(0.52,0.50,0.47),trim=(0.34,0.35,0.36), accent=(0.48,0.52,0.55))
b.colors["glass"]=(0.18,0.22,0.26); b.colors["door"]=(0.52,0.56,0.58); b.colors["stone"]=(0.85,0.84,0.80)
t=T(b,b.cx,b.cy,50.0)  # u along hangar (NE), v across (NW); footprint u -194..131, v -47..48
U0,U1=-192,129
# egg/catenary profile across width (v,h), near-vertical sides
prof=[(-45.2,0),(-44.8,12.5),(-42.4,27),(-37.6,38.6),(-28.9,45.8),(-17.3,49.8),(0,51.6),(17.3,49.8),(28.9,45.8),(37.6,38.6),(42.4,27),(44.8,12.5),(45.2,0)]  # indep: 296.5ft wide, shell to ~51.6m; 175.32ft=53.44m incl monitor (not 192ft)
def shell(u0,u1,mat="roof",scale=1.0):
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        b.quad(mat,t.P(u0,v0*scale,h0*scale),t.P(u1,v0*scale,h0*scale),t.P(u1,v1*scale,h1*scale),t.P(u0,v1*scale,h1*scale))
shell(U0,U1)
for u in range(-180,121,48):  # faint arch-rib rhythm (render1 grid too strong)
    shell(u,u+1.0,mat="accent",scale=1.004)
# end caps (fan over profile) + six door panels + pocket beam + pillars
for u,sgn in [(U0,-1),(U1,1)]:
    cen=t.P(u,0,20)
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        b.tri("wall",cen,t.P(u,v0,h0),t.P(u,v1,h1))
    for k in range(6):
        vc=-27.5+k*11
        t.box(u+sgn*0.7,vc,0,36.6,1.2,10.6,"door")
    t.box(u+sgn*1.2,0,36.6,42.6,3.2,108,"accent")       # pocket beam protruding sides
    for vc in (-37,37):
        t.box(u+sgn*0.8,vc,0,42.6,3.0,5.0,"wall")       # door pocket pillars
    t.box(u+sgn*0.5,0,0,3.2,1.0,66,"trim")              # door base rail/windows band
# ridge monitor full length
t.box((U0+U1)/2,0,51.0,53.44,U1-U0-24,4.0,"trim")  # full-length ridge monitor to nomination height
# low white annex strip along SE side base (photo), windows
t.box(-35,-45.2,0,6.0,235,3.6,"stone")
t.row("-v",-35,-45.2,220,3.6,16,1.6,4.4,w=4.0)
MATS=[{"kind":"substituteText","label":"SAH Archipedia (cache nomination absent; NOT nomination-reviewed)","url":"https://sah-archipedia.org/buildings/OR-01-057-0011"},
 {"kind":"substituteText","label":"Tillamook Air Museum specs","url":"https://www.tillamookair.com/"},
 {"kind":"substitutePhoto","label":"Exterior end/side photo viewed","url":"https://dinkumtribe.com/tillamook-air-museum-reasons-to-visit/"}]
finish(b,36.6,53.44,
 ["Substitute text: 1072x296ft, 192ft high, 51 catenary wood arch trusses, six 30-ton sliding doors, 120x220ft opening, hollow door-pocket enclosures at ends",
  "Substitute photo viewed: rust-red arched corrugated shell, grey 6-panel end doors, protruding pocket beam+pillars, shallow arch above doors, low white side annex"],
 ["No cached nomination Text/Photos for 89000201 and NPS not fetched per instruction; substitute sources only, nomination not photo-reviewed",
  "Footprint 325x95m matches stated 327x90m approx; arch profile estimated egg/catenary, rib count simplified from 51",
  "ContributingBuildings=2 in queue but footprint is Hangar B alone (Hangar A burned 1992); modelled as single hangar"],
 materials=MATS, az=AZ,
 height_note="Nomination 175.32ft=53.44m incl monitor adopted (Overture 59.0 and substitute 192ft rejected); door head 36.6 from substitute 120ft doors, unverified in nomination")
