#!/usr/bin/env python3
"""Okeene Flour Mill (76001555), Off OK 51, Okeene.
Evidence: Three-story frame milling building with adjoining one-story warehouse/loading dock (1926 description); photo: tall white gabled mill lettered OKEENE MILLING COMPANY beside long low gabled warehouse on raised dock.
MATCH: chosen GERS f04d75f7-caaf-4693-a255-32a6ce78cf00 v2, score 15.9, dist 24.1m, area 267.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: nearest 24.1m named Sooner Co-op Elevator, height 16.1m; may be successor elevator on mill site; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=27.6m at 14.4deg, v=9.7m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="76001555"; NAME='Okeene Flour Mill'; GERS="f04d75f7-caaf-4693-a255-32a6ce78cf00"
ANG=14.4; EAVE=11.0; TOTAL=14.5; W=27.6; D=9.7
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-98.32059258,36.11755412)
FOOTPRINTS=[{'gersId': 'f04d75f7-caaf-4693-a255-32a6ce78cf00', 'version': 2, 'outline': [[-98.3204302, 36.117543], [-98.3204575, 36.1176277], [-98.3207549, 36.1175653], [-98.3207277, 36.1174805], [-98.3204302, 36.117543]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a669abed819458c0d66f26a60b0f424082902c60829458c0464daa6c0e0f424008628f3f879458c07d5237610c0f4240f79a79cd869458c078b5dc99090f4240a669abed819458c0d66f26a60b0f4240",-98.32059258,36.11755412)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(F,t,1.05,1.0,3.22)
    for t in [0.333, 0.667]: s.win(Lf,t,0.95,1.0,3.22); s.win(Rt,t,0.95,1.0,3.22)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Bk,t,0.95,1.0,3.22)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(F,t,1.05,4.57,6.88)
    for t in [0.333, 0.667]: s.win(Lf,t,0.95,4.57,6.88); s.win(Rt,t,0.95,4.57,6.88)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Bk,t,0.95,4.57,6.88)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(F,t,1.05,8.23,10.5)
    for t in [0.333, 0.667]: s.win(Lf,t,0.95,8.23,10.5); s.win(Rt,t,0.95,8.23,10.5)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Bk,t,0.95,8.23,10.5)
    # STAGE3 features/materials
    s.box(-W2,-W2*0.1,-D2,D2,0,4.0,mat='wall'); s.roof_gable(-W2,-W2*0.1,-D2,D2,4.0,6.2,axis='u',over=0.3); s.box(-W2,D2*0+W2,D2,D2+0.9,0.9,1.1,mat='trim')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.win(F,t,2.0,0.2,3.0,'door') for t in (0.18,0.34)]
    s.box(-6.5,6.5,D2,D2+0.16,9.1,10.25,mat='trim')  # OKEENE MILLING lettering band (lettering itself not modelled)
    [s.win(F,t,1.0,1.4,3.4) for t in (0.62,0.76,0.9)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.5m from documented storeys + photo proportion; Overture height 16.113527297973633 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
