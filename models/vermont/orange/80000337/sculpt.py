#!/usr/bin/env python3
"""Newton, Marvin, House (80000337), Brookfield Center, Orange County, VT.
Evidence: c.1835 Marvin Newton House, late vernacular Federal, 2.5 stories 5x2 bays, symmetrical, gable roof standing seam over shingles, no eaves overhang, molded cornice short flush returns, original 12/12 sash plain surrounds, central frontispiece pilasters+entablature+transom, south kitchen entrance, clapboard unpainted/weathered, 1-story rear ell 1854, carriage shed rear-left moved 1970 noncontributing (Sec.7, not modelled as historic). Photo 1 viewed looking east: weathered boards, 5-bay front, side 2 bays, chimney.
Match: assumptive nearest 8.2m score 31.8 (<34) on Ridge Rd, size 172m2 incl. ell vs main block; larger b5da5355 (27.3m) rejected.
Footprint problem: assumptive identity (score<34); outline includes rear ell; main block+ell modelled inside.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -14.6 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='80000337'; NAME='Newton, Marvin, House'; GERS='fbdb237d-81af-4a95-a9ce-a80cdd11fc81'
ANG=-14.6; EAVE=5.8; TOTAL=9.4
WALL=[0.48, 0.41, 0.34]; ROOF=[0.42, 0.44, 0.46]; ACCENT=[0.35, 0.3, 0.26]; TEXTURE='clapboard'
ANCHOR=(-72.6016067, 44.024087900000005)
FOOTPRINTS=[
 {'gersId': 'fbdb237d-81af-4a95-a9ce-a80cdd11fc81', 'version': 1, 'outline': [[-72.6015232, 44.0240509], [-72.6014932, 44.0241259], [-72.6016952, 44.0241679], [-72.6017332, 44.0240719], [-72.6016022, 44.0240449], [-72.6015932, 44.0240659], [-72.6015232, 44.0240509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('0103000000010000000700000042f2295b7f2652c03d789219140346400cb155dd7e2652c048beb78e16034640408a952c822652c0770e0aef17034640b7baf7cb822652c055a0bbc914034640e88c83a6802652c05b913de713034640bedfc380802652c072b966971403464042f2295b7f2652c03d78921914034640',-72.6016067,44.024087900000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7,7,-4.25,4.25,0,5.8)
    s.roof_gable(-7,7,-4.25,4.25,5.8,8.6,axis="u",over=0.06)  # documented flush, no-overhang cornice
    s.walls(-3.5,2.5,4.25,8.0,0,3.1)
    s.roof_gable(-3.5,2.5,4.25,8.0,3.1,4.9,axis="v",over=0.12)
    s.win(((-7,-4.25),(7,-4.25)),0.5,1.15,0.15,2.65,"door")
    for u in (-5.6,-2.8,2.8,5.6):
        s.win(((-7,-4.25),(7,-4.25)),(u+7)/14,1.05,0.95,2.85); s.win(((-7,-4.25),(7,-4.25)),(u+7)/14,1.05,3.6,5.35)
    s.win(((-7,-4.25),(7,-4.25)),0.5,1.05,3.6,5.35)
    for x in (-7,7):
        for v in (-2.1,2.1):
            s.win(((x,-4.25),(x,4.25)),(v+4.25)/8.5,1.0,0.95,2.85); s.win(((x,-4.25),(x,4.25)),(v+4.25)/8.5,1.0,3.6,5.35)
    s.win(((7,-4.25),(7,4.25)),0.5,0.95,0.15,2.45,"door")
    for u in (-2,0.8): s.win(((-3.5,8.0),(2.5,8.0)),(u+3.5)/6,0.95,0.85,2.45)
    s.steps(((-7,-4.25),(7,-4.25)),0.5,w=1.8,top=0.45,n=3)
    for u in (-5.6,5.6):  # rear elevation, regular bays flanking the ell
        s.win(((-7,4.25),(7,4.25)),(u+7)/14,1.0,0.95,2.85); s.win(((-7,4.25),(7,4.25)),(u+7)/14,1.0,3.6,5.35)
    for x in (-3.5,2.5):  # ell side elevations
        for v in (5.5,7.0): s.win(((x,4.25),(x,8.0)),(v-4.25)/3.75,0.9,0.85,2.45)
    s.band(-7,7,-4.25,4.25,0,0.45,mat="accent",off=0.05)
    s.band(-7,7,-4.25,4.25,5.52,5.8,mat="wall",off=0.02)  # flush molded cornice, no projecting trim eave band
    for u in (-7,7): s.box(u-0.14,u+0.14,-4.4,-3.7,5.45,5.82,mat="wall")  # short flush cornice returns
    s.win(((-7,-4.25),(7,-4.25)),0.5,1.05,2.68,3.0)  # frontispiece transom
    s.box(-0.9,0.9,-4.58,-4.2,3.02,3.4,mat="trim")  # entablature/cornice shelf above transom
    for u in (-0.72,0.72): s.box(u-0.13,u+0.13,-4.48,-4.22,0.15,3.02,mat="trim")
    s.chimney(4.6,0,7.4,9.4,w=0.8,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m, gable ridge 8.6m, south chimney 9.4m; Overture height 8.5m near ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
