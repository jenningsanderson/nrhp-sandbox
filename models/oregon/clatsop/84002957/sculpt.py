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
 {'gersId':'d08a56c9-5408-4055-96f9-a472e139ab1f','version':4,
  'outline':[[-123.8260986,46.1868845],[-123.8261131,46.1869915],[-123.8262713,46.1869812],[-123.826267,46.1869496],[-123.8266344,46.1869257],[-123.8266107,46.18675],[-123.8264356,46.1867613],[-123.8264325,46.1867384],[-123.8262402,46.1867508],[-123.8262429,46.186771],[-123.8261054,46.18678],[-123.8261137,46.1868411],[-123.8262512,46.1868322],[-123.8262604,46.1869005],[-123.8261911,46.186905],[-123.8261875,46.1868787],[-123.8260986,46.1868845]]},
]
footprints.use(FOOTPRINTS, name='Grace Episcopal Church and Rectory')
from _oregon_helpers import finish,panels,band,T
REF="84002957"; AZ=180
# Text: Gothic Revival wood church 1885-86 steep gables, pointed-arch stained
# glass, square belfry tower w/ corner spires+louvered arches, N porch double
# doors+stairs, round window, crosses; 1955 parish hall W horizontal siding
# gable N w/ square+triangular windows; 1916 Arts&Crafts rectory E 1.5-story
# shingled, gable+cross gable N, white. All painted white.
# Photos N elevation: church gable+tower center, parish hall W low, rectory E house.
# Footprint merged complex 41x28: parish W, church center-S, rectory NE.
b=B(REF,wall=(0.92,0.90,0.85),roof=(0.45,0.42,0.40),trim=(0.96,0.95,0.92),accent=(0.35,0.33,0.30))
t=T(b,0,0,-5)
# parish hall west
t.walls(-16,-1,23,18,4.6,mat="wall"); t.gable(-16,-1,23,18,4.6,8.2,axis="v",over=0.4)
t.row("+v",-16,-1,23,18,6,1.2,3.6,w=1.6); t.panel(-16,8,0,1,5.2,7.0,w=2.4)  # N gable windows
# church nave center
t.walls(6,-2,11,15,6.0,mat="wall"); t.gable(6,-2,11,15,6.0,11.2,axis="v",over=0.45)
t.row("+u",6,-2,11,15,4,2.0,5.2,w=1.1,arch=True)   # E stained glass
t.row("-u",6,-2,11,15,4,2.0,5.2,w=1.1,arch=True)   # W
t.panel(3.8,5.5,0,1,2.0,5.0,w=1.1,arch=True); t.panel(8.2,5.5,0,1,2.0,5.0,w=1.1,arch=True)
t.panel(6,5.5,0,1,0.4,3.4,w=1.8,mat="door",arch=True)  # N double doors
t.box(6,6.6,3.6,4.0,4.2,2.2,mat="roof")            # porch gable slab
t.box(6,5.5,7.6,8.9,1.3,0.18,mat="glass")          # round window (square panel)
t.box(6,5.5,11.2,12.4,0.16,0.16,mat="trim"); t.box(6,5.5,11.85,12.0,0.8,0.14,mat="trim")  # cross
# iter3 indep: belfry tower at SW corner per text (looking S from N, SW is right of
# north gable in photo 1 -- iter2 NW placement misread the photo)
t.walls(1.2,-7.0,3.8,3.8,13.2,mat="wall"); t.slab(1.2,-7.0,4.3,4.3,13.55,mat="trim")
t.panel(1.2,-8.9,0,-1,9.5,12.4,w=1.2,arch=True); t.panel(-0.7,-7.0,-1,0,9.5,12.4,w=1.2,arch=True)
t.panel(1.2,-5.1,0,1,2.0,5.0,w=1.1,arch=True)  # arched window facing north, tower 1st floor
for du,dv in [(-1.7,-1.7),(1.7,-1.7),(1.7,1.7),(-1.7,1.7)]:
 t.pyramid(1.2+du,-7.0+dv,0.85,0.85,13.55,16.0,mat="roof")  # corner spires
# rectory east-north
t.walls(6.5,9.8,12.5,8.6,4.8,mat="wall"); t.gable(6.5,9.8,12.5,8.6,4.8,7.6,axis="u",over=0.45)
t.gable(6.5,11.5,5.5,5.2,4.8,7.0,axis="v",over=0.35)       # N cross gable
t.row("+v",6.5,9.8,12.5,8.6,5,1.1,3.4,w=1.2); t.row("+v",6.5,9.8,12.5,8.6,4,5.0,6.6,w=1.0)
t.row("+u",6.5,9.8,12.5,8.6,3,1.1,3.4,w=1.2)
t.box(0.2,7.5,2.6,3.0,3.5,2.0,mat="roof")          # covered passage church-rectory
# iter3 indep: cruciform transept arm E-W (text: cross plan, 4 gabled ends), porch
# steps, round-window mullions, parish-hall ridge skylight (text)
t.walls(5.5,-2,14,6.5,6.0,mat="wall"); t.gable(5.5,-2,14,6.5,6.0,10.0,axis="u",over=0.4)
t.panel(12.5,-2,1,0,2.0,5.2,w=1.4,arch=True)
for i,(yy,hh) in enumerate([(7.6,0.18),(7.15,0.42),(6.75,0.66)]): t.box(6,yy,0,hh,3.2,0.85,mat="stone")
t.box(6,5.62,7.6,8.9,0.12,0.1,mat="trim"); t.box(6,5.62,8.18,8.32,1.3,0.1,mat="trim")
t.box(-16,-1,8.15,8.5,0.8,15,mat="glass")
finish(b=b,ref=REF,az=AZ,eave=6.0,total=16.0,
 evidence=["Text: Gothic wood church steep gables/pointed stained glass/belfry tower corner spires/N porch; 1955 parish hall W; 1916 shingled rectory E cross gable; all white",
           "Photos viewed: N elevation church gable+tower, low parish hall, rectory house E, SE church view"],
 gaps=["Tower placed NW per N-elevation photo (text says SW corner); cruciform transepts simplified to nave+porch; contributing=2, parish hall included as attached mass"],
 mismatch="Single merged footprint for church+parish hall+rectory complex; masses composed within envelope")
