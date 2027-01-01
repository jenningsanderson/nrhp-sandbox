#!/usr/bin/env python3
"""Kettle-Jens House (83001325), 498 32nd Rd., Clifton, Colorado.
Evidence: Nomination + Photo 1 viewed: 1.5-story Queen Anne frame two porches several gables tower conical spire, large front gambrel/gable arch window diamond, wraparound porch posts, shingle siding.
MATCH: assumptive nearest score33 dist7m 179m2; flagged <34.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 88.5deg, W=17.8m D=11.1m centred CU=1.66 CV=0.38 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83001325"; NAME='Kettle-Jens House'; GERS="5a3f7f8d-76b3-48ae-af12-9a6313d92022"
ANG=88.5; EAVE=3.8; TOTAL=7.6; W=17.8; D=11.1; CU=1.66; CV=0.38
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-108.459052575,39.076953591666665)
FOOTPRINTS=[
 {'gersId': '5a3f7f8d-76b3-48ae-af12-9a6313d92022', 'version': 2, 'outline': [[-108.4590962, 39.0768892], [-108.458998, 39.0768873], [-108.4589972, 39.0769101], [-108.4589942, 39.07691], [-108.4589909, 39.0770104], [-108.4590067, 39.0770107], [-108.4590055, 39.077048], [-108.459118, 39.0770503], [-108.4591212, 39.0769526], [-108.4591031, 39.0769522], [-108.4591045, 39.0769112], [-108.4590954, 39.0769111], [-108.4590962, 39.0768892]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000D000000F22D07D5611D5BC032B55B81D78943407BBB2539601D5BC0277D6B71D789434028BDCA35601D5BC0B51DAE30D889434070833529601D5BC0205ED72FD8894340582A5E1B601D5BC0D7B90E7ADB8943404649A35D601D5BC096F8927CDB894340C9CB9A58601D5BC0711C78B5DC89434051C07630621D5BC0D152C3C8DC8943409EB9E23D621D5BC0CC2B3295D989434080FFF7F1611D5BC0792DD791D9894340923CD7F7611D5BC01A59E839D88943409E2FACD1611D5BC085991139D8894340F22D07D5611D5BC032B55B81D7894340",-108.459052575,39.076953591666665)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2+0.8,CU-W2+4.2,CV+D2-3.4,CV+D2,0,6.4,mat='wall'); s.pyramid(CU-W2+2.5,CV+D2-1.7,2.1,2.1,6.4,9.8)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.4,3.0,3.25,mat='roof')
    for u in (CU-W2+0.6,CU,CU+W2-0.6): s.column(u,CV+D2+2.1,0.5,3.0,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.56m ~eave; gable/tower form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
