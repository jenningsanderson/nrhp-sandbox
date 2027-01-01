#!/usr/bin/env python3
"""Littleton Town Hall (80000876), 2450 W. Main St., Littleton, Colorado.
Evidence: Nomination + Photo 1 facade detail viewed: 1920 2.5-story rectangular town hall 50ft frontage, north facade architectural terra cotta Italianate ornament, arched windows, pointed lancet arcade ground floor (entrance/firehouse arches), roof tiles.
MATCH: score90 point-in but footprint 2144m2/76x39m named Thomas House is merged downtown block, not 50ft-frontage hall alone — flagged merged/oversize, chosen as only point-in candidate.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.7deg, W=76.0m D=39.4m centred CU=0.94 CV=2.27 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000876"; NAME='Littleton Town Hall'; GERS="ef660b3e-65ba-4e1f-a721-42c88e9ad416"
ANG=-0.7; EAVE=8.2; TOTAL=9.0; W=76.0; D=39.4; CU=0.94; CV=2.27
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.5, 0.36, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='terra-cotta'
ANCHOR=(-105.01675421875,39.61340426875)
FOOTPRINTS=[
 {'gersId': 'ef660b3e-65ba-4e1f-a721-42c88e9ad416', 'version': 2, 'outline': [[-105.0171699, 39.6136072], [-105.0171833, 39.6135917], [-105.0171857, 39.6133816], [-105.0170966, 39.613381], [-105.0170957, 39.6134531], [-105.0169997, 39.6134524], [-105.0170019, 39.6132764], [-105.016831, 39.6132751], [-105.0168297, 39.6133856], [-105.0164824, 39.6133831], [-105.0164833, 39.6133092], [-105.0163934, 39.6133085], [-105.0163942, 39.6132429], [-105.0163029, 39.6132422], [-105.0162995, 39.6135793], [-105.0163183, 39.613599], [-105.0171699, 39.6136072]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000070BEC74F19415AC0894B44AE8ACE434064E2FB8719415AC06C4C3E2C8ACE43405EDD0C9219415AC0ECFBCB4983CE4340DC77561C18415AC06F7EC34483CE4340BE19901818415AC09E1095A185CE4340ADE2E88516415AC08CD3B59B85CE4340121E238F16415AC04DB450D77FCE4340C6A354C213415AC0BFF968CC7FCE43407FC6E0BC13415AC02EEB596B83CE43406A3D320C0E415AC0A535615683CE4340889BF80F0E415AC0002B76EA80CE4340B237E7960C415AC0EEED96E480CE43400536429A0C415AC08A004CBE7ECE43401E95511B0B415AC078C36CB87ECE43403CDC0E0D0B415AC0548039C489CE4340E234E95B0B415AC0DDED7A698ACE434070BEC74F19415AC0894B44AE8ACE4340",-105.01675421875,39.61340426875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=10
    for i,(h0,h1) in enumerate([(0.45, 3.1), (5.1, 7.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.6,h0,h1,'gothic')
            s.win(Bk,t,1.6,h0,h1,'gothic')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.6,h0,h1,'gothic')
            s.win(Rt,t,1.6,h0,h1,'gothic')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.94m merged-block average, rejected; 2.5-story form eave 8.2.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
