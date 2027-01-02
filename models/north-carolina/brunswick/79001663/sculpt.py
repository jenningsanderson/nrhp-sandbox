#!/usr/bin/env python3
"""Brunswick County Courthouse (79001663), Davis and Moore Sts., Southport.
Evidence: NPS PDFs not-digitized placeholders. NARA nomination extract: c.1844 plain two-story stuccoed-brick courthouse, three bays wide by seven bays long, gable-roof rectangle with slightly parapetted front gable, one-story flat-roof porch over main entrance, double doors below fanlight, mousetooth cornice, 8/8 sash with stone sills, simple board belfry on ridge behind front parapet with flat roof, hemispherical dome and metal finial; 1960s wings flank rear half (outside chosen footprint, not modelled). Front faces SE to Moore St/water (+v in frame).
MATCH: Chosen candidate 0: score 30.8, dist 9.2 m, area 317.6 m2, 10.2x31.2 m rectangle matching 3x7-bay main block and NW-SE street grid. Candidate 1 (480 m2, west) read as wings/adjacent mass and candidate 2 (878 m2 merged, east) rejected; scores of top three are within 0.5, hence identity held.
Frame: u width 10.2m at -146.3deg, v depth 31.2m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001663"; NAME='Brunswick County Courthouse'; GERS="1a79e16f-68a5-4fc1-9d3e-e812118491e9"
ANG=-146.3; EAVE=7.4; TOTAL=12.8; W=10.2; D=31.2
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-78.017703375,33.918831375)
FOOTPRINTS=[{'gersId': '1a79e16f-68a5-4fc1-9d3e-e812118491e9', 'version': 2, 'outline': [[-78.0177511, 33.9189737], [-78.0178428, 33.9189233], [-78.0176557, 33.918689], [-78.0175639, 33.9187395], [-78.0177511, 33.9189737]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f47d82d5228153c02bb121eea0f54040059e2056248153c0268458479ff54040a2855f45218153c0f418e59997f54040c60556c41f8153c08e05854199f54040f47d82d5228153c02bb121eea0f54040",-78.017703375,33.918831375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,10.3,axis='v',over=0.35)
    s.box(-W2-0.15,W2+0.15,D2-0.5,D2+0.25,EAVE,10.55,mat='wall')  # parapetted front gable (approx. slab)
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
    for t in (0.2,0.8):
        s.win(F,t,1.05,1.1,3.1); s.win(F,t,1.05,4.4,6.6)
        s.win(Bk,t,1.05,1.1,3.1); s.win(Bk,t,1.05,4.4,6.6)
    s.win(F,0.5,1.8,0.2,3.3,'door'); s.win(F,0.5,1.5,3.45,4.25,'arch')  # fanlight
    s.win(F,0.5,1.05,4.4,6.6); s.win(Bk,0.5,1.4,0.2,3.1,'door')
    for seg in (((-W2,-D2),(-W2,D2)),((W2,D2),(W2,-D2))):
        for i in range(7):
            t=(i+0.5)/7
            s.win(seg,t,1.05,1.1,3.1); s.win(seg,t,1.05,4.4,6.6)
    s.box(-3.4,3.4,D2,D2+2.4,3.55,3.85,mat='roof')  # one-story flat porch roof
    for u in (-3.1,3.1):
        s.column(u,D2+2.15,0.25,3.55,0.30)
    s.box(-3.5,3.5,D2,D2+2.5,0,0.28,mat='trim')
    s.band(-W2,W2,-D2,D2,7.0,7.4,mat='trim',off=0.12)  # mousetooth cornice (band approx.)
    s.box(-1.05,1.05,D2-4.6,D2-2.5,9.7,11.7,mat='wall')  # board belfry behind front parapet
    s.cyl(0,D2-3.55,1.15,11.7,12.45,mat='roof',seg=12)  # hemispherical dome approx.
    s.column(0,D2-3.55,12.4,13.3,0.06,mat='trim')  # finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 12.8m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
