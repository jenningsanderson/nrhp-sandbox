# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'b7a8b3c3-885d-49b6-9292-1392ed7a0165','version':2,
  'outline':[[-121.5283272,45.7048114],[-121.5287366,45.7048087],[-121.5287279,45.7042548],[-121.5284308,45.7042573],[-121.5284328,45.7043769],[-121.5283755,45.7043774],[-121.5283776,45.7045005],[-121.5281899,45.704502],[-121.5281859,45.7042516],[-121.5279082,45.7042538],[-121.5279113,45.7044452],[-121.5276052,45.7044476],[-121.5276018,45.7042338],[-121.5272258,45.7042367],[-121.5272327,45.7046678],[-121.5282242,45.7046601],[-121.5282229,45.7045752],[-121.5282553,45.704575],[-121.5282575,45.7047317],[-121.528326,45.7047313],[-121.5283272,45.7048114]]},
]
footprints.use(FOOTPRINTS, name='Hood River High School')
from _oregon_helpers import finish,T
REF="99000534"; AZ=0
# Text: Jacobethan 1927, U-plan, 3 stories N/2 S slope, tan brick common bond,
# steep gabled roof gabled parapets terra-cotta coping/finials, soldier courses,
# multi-light grouped windows bays, arched tracery, S portal entrances gothic
# openings in U-wing ends. Non-contributing multipurpose W 1971 + library E 1994.
# Photos: N long elevation steep roof grouped windows; S U-wings gable ends.
# Footprint 4946m2 117x64 merged campus incl additions: HELD. Sculpt original U
# within W/center footprint: N bar + W/E wings.
b=B(REF,wall=(0.72,0.55,0.38),roof=(0.38,0.34,0.32),trim=(0.88,0.82,0.72),accent=(0.45,0.36,0.28))
t=T(b,0,0,0)
# north bar
t.walls(2,25.5,88,17,10.3,mat="wall"); t.gable(2,25.5,88,17,10.3,15.2,axis="u",over=0.5)
# west + east wings south
for cu in (-38,38):
 t.walls(cu,0,16,52,9.6,mat="wall"); t.gable(cu,0,16,52,9.6,14.4,axis="v",over=0.5)
 t.panel(cu,-26,0,-1,0.3,4.2,w=2.6,mat="door",arch=True)   # S gothic portal
 t.panel(cu,-26,0,-1,5.6,8.6,w=2.6,arch=True)              # S gable tracery window
 t.box(cu,-26.2,14.4,15.6,0.5,0.5,mat="trim")              # finial
for f,h0 in enumerate((1.4,4.6,7.8)):
 t.row("+v",2,25.5,88,17,16,h0,h0+2.15,w=3.3)              # iter3: N grouped multi-light bays wider/taller (photo 3)
 t.row("-v",2,25.5,88,17,12,h0,h0+2.15,w=2.9)              # courtyard S of bar
for cu in (-38,38):
 for h0 in (1.4,4.6,7.6):
  t.row("-u" if cu<0 else "+u",cu,0,16,52,8,h0,h0+2.15,w=2.7)
  t.row("+u" if cu<0 else "-u",cu,0,16,52,8,h0,h0+2.15,w=2.7)
t.box(2,34.2,10.3,12.6,10,0.6,mat="wall")                   # N gabled parapet center hint
t.box(2,34.2,12.6,13.6,0.5,0.5,mat="trim")
# iter3 indep: soldier-course bands, wing gable parapet trim+finials enlarged,
# N gabled parapets (photos 1,3); HELD stays
for h in (3.55,6.75,9.85): t.box(2,34.15,h,h+0.32,88,0.3,mat="trim")
for cu in (-38,38):
 t.box(cu,-26.15,9.6,11.0,5.5,0.45,mat="wall"); t.box(cu,-26.15,11.0,11.35,3.6,0.5,mat="trim")
 t.pyramid(cu,-26.15,1.1,1.1,14.3,15.9,mat="trim")
for dx in (-30,-10,14,34): t.box(2+dx,34.15,10.3,12.3,6,0.55,mat="wall")
finish(b=b,ref=REF,az=AZ,eave=10.3,total=15.9,
 evidence=["Text: Jacobethan U-plan tan brick, steep gables/gabled parapets/finials, grouped multi-light windows, S gothic portals in wing ends; library E + multipurpose W non-contributing",
           "Photos viewed: N elevation long steep-roof block, S view U-wings gable ends arched openings"],
 gaps=["Slope 3-vs-2 stories flattened; auditorium/gym wing interiors not distinguished"],
 mismatch="HELD: footprint 4946m2 merged campus incl 1994 library E / 1971 multipurpose W; original U sculpted within, E addition area left unmodeled",
 held="Footprint merged with non-contributing additions (4946m2 campus polygon); rematch/split to 1927 U-plan school before publish")
