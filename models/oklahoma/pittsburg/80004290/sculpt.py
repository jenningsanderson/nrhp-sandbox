#!/usr/bin/env python3
"""Mine Rescue Station Building (80004290), 509 South 3rd St., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. Mine Rescue Station Building: 1910 two-story red brick (later painted tan with brown trim), 1914 one-story north wing, flat/parapet roof with stepped central parapet (photo), regular rectangular windows, central entrance with steps; photo front viewed.
MATCH: score 90.0 point-in-footprint area 251.1, margin 53.9 over 99.8m2 neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -15.7deg from east; model rect u[-9.44,9.44] v[-6.67,6.67] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004290"; NAME='Mine Rescue Station Building'; GERS="a33b3607-2c16-4cdf-a1d8-f9da59bf27be"
ANG=-15.73; EAVE=7.8; TOTAL=8.6
U0,U1,V0,V1=-9.44,9.44,-6.67,6.67
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-95.76840658,34.92627470)
FOOTPRINTS=[
 {'gersId': 'a33b3607-2c16-4cdf-a1d8-f9da59bf27be', 'version': 4, 'outline': [[-95.7682872, 34.9263096], [-95.7684858, 34.9263558], [-95.7685259, 34.9262398], [-95.7683274, 34.9261936], [-95.7682872, 34.9263096]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000de7b139e2bf157c045fc1e50917641402f9c10df2ef157c0dfbaacd39276414041a841872ff157c075a098068f764140bae7af462cf157c0dbe10a838d764140de7b139e2bf157c045fc1e5091764140",-95.76840658,34.92627470)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1,V0,V1,0,EAVE); s.box(U0+3,U1,V0,V1,EAVE,EAVE+0.4,mat='roof'); s.walls(U0,U0+4,V0+2,V1-2,0,3.8)
    [s.win(F,t,1.2,h,h+2.2) for t in (0.35,0.55,0.75,0.92) for h in (1.0,4.8)]; s.win(F,0.2,1.4,0.2,3.0,'door'); [s.win(Bk,t,1.2,h,h+2.2) for t in (0.4,0.65,0.88) for h in (1.0,4.8)]
    s.band(U0+3,U1,V0,V1,7.3,7.8,mat='trim',off=0.09); s.box((U0+U1)/2-2,(U0+U1)/2+2,V1-0.2,V1+0.3,7.8,8.8,mat='wall'); s.steps(F,0.2,w=2.2,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
