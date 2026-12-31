#!/usr/bin/env python3
"""Booker T. Washington High School (100006878), 234 Carver Ave., Philadelphia.
Evidence: 1948 one-story concrete-block school (L.L. Brasfield), long side-gable asphalt roof, scored red-brick veneer added 1959, central east entrance between pilasters once extending above roofline, 12-light steel awning windows in classroom groups of five on east/west, 1959 flat-roof gymnasium/auditorium+cafeteria addition at south end with taller gym volume and flat-roof hyphen entrance. NPS Text/Photos not digitized; MDAH nomination PDF substitute read, exterior photos viewed.
MATCH: polygon-overlap campus footprint area ~3368 m2 chosen over 102 m2 annex at NPS point: nomination main+addition is the large merged east-side complex; explicit rejection of top-scored annex, flagged merged/complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at -90deg, +v toward front (0deg from east). Blocks (ou,ov,W,D,eave,roof): [(28, 8, 46, 14, 4.8, 'gable_u'), (-18, 2, 34, 30, 6.4, 'flat'), (2, 6, 10, 16, 4.2, 'flat')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='100006878'; NAME='Booker T. Washington High School'; GERS='cf6e72fa-379e-45ac-bb8d-52ca0fa56df2'
ANG=-90; EAVE=4.8; TOTAL=6.4; W=46; D=14
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-89.1180943,32.7787552)
FOOTPRINTS=[
 {'gersId': 'cf6e72fa-379e-45ac-bb8d-52ca0fa56df2', 'version': 4, 'outline': [[-89.1178657, 32.778859], [-89.1179167, 32.7788592], [-89.117914, 32.7794871], [-89.1181098, 32.7794877], [-89.1181125, 32.7788575], [-89.118134, 32.7788576], [-89.1181349, 32.7786443], [-89.1181697, 32.7786444], [-89.1181694, 32.7787234], [-89.1183518, 32.7787239], [-89.1183521, 32.7786418], [-89.118497, 32.7786422], [-89.1184979, 32.7784167], [-89.1180339, 32.7784153], [-89.1180342, 32.7783476], [-89.1179216, 32.7783473], [-89.1179198, 32.7787645], [-89.1179429, 32.7787645], [-89.1179427, 32.7788096], [-89.117866, 32.7788094], [-89.1178657, 32.778859]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000150000007db4931c8b4756c0fe98d6a6b1634040be897cf28b4756c0281884a8b1634040656f29e78b4756c0b213b93bc66340409315681c8f4756c02f91c140c6634040ec2fbb278f4756c0465f419ab1634040eca2e8818f4756c0db1e189bb16340400a01af858f4756c0c1dbcd9daa6340403338a517904756c0559ba49eaa634040d4186316904756c0a1d05735ad6340400e9b6d13934756c08a8e8939ad6340406dbaaf14934756c03826d588aa63404025eb7074954756c08b24308caa63404042493778954756c083948e28a363404070140fde8d4756c05f1ad01ca3634040cf3351df8d4756c0c575e7e4a06340407ddf09078c4756c0073763e2a063404041237dff8b4756c095641d8eae634040e89260608c4756c095641d8eae63404053d3895f8c4756c0cae77008b0634040ddd3d51d8b4756c0a068c306b06340407db4931c8b4756c0fe98d6a6b1634040',-89.1180943,32.7787552)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(5.0,51.0,1.0,15.0,0,4.8)
    s.roof_gable(5.0,51.0,1.0,15.0,4.8,6.4,axis='u',over=0.35)  # Stage-5: lower side-gable pitch
    s.walls(-35.0,-1.0,-13.0,17.0,0,7.6)  # taller 1959 gym volume
    s.box(-34.85,-1.15,-12.85,16.85,7.6,7.92,mat="roof"); s.band(-35.0,-1.0,-13.0,17.0,7.25,7.6,mat="trim",off=0.09)  # gym parapet
    s.walls(-3.0,7.0,-2.0,14.0,0,4.2)
    s.box(-3.15,7.15,-2.15,14.15,4.2,4.55,mat="roof")
    # Openings/features (bay rhythm from nomination/photos)
    F=((5.0,15.0),(51.0,15.0)); Bk=((51.0,1.0),(5.0,1.0))
    Lf=((5.0,1.0),(5.0,15.0)); Rt=((51.0,15.0),(51.0,1.0))
    # Stage-5: large 12-light steel classroom windows in groups of five (MDAH photo p.44)
    for c in (11.5,19.5,36.5,44.5):
        for k in range(5):
            s.win(F,(c-2.2+1.1*k-5.0)/46,0.92,1.05,3.95)
            s.win(Bk,1-(c-2.2+1.1*k-5.0)/46,0.92,1.05,3.95)
    s.win(F,0.5,1.9,0.15,2.9,"door")  # central entrance
    s.box(25.9,26.55,15.0,15.38,0,5.7,mat="trim"); s.box(29.45,30.1,15.0,15.38,0,5.7,mat="trim")  # entrance pilasters above roofline
    s.box(25.9,30.1,15.0,15.3,4.55,4.9,mat="trim"); s.steps(F,0.5,w=3.0,top=0.45,n=3)
    for t in [0.3, 0.7]: s.win(Lf,t,0.95,1.2,3.6); s.win(Rt,t,0.95,1.2,3.6)
    for t in [0.1,0.3,0.5,0.7,0.9]: s.win(((-35.0,17.0),(-1.0,17.0)),t,2.2,4.7,6.9)  # gym high windows
    s.win(((-3.0,14.0),(7.0,14.0)),0.5,1.7,0.15,2.7,"door")  # hyphen entrance
    for t in [0.18,0.82]: s.win(((-3.0,14.0),(7.0,14.0)),t,1.1,1.1,3.3)
    # Details (porch, chimneys, documented features)
    s.band(5.0,51.0,1.0,15.0,4.45,4.75,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
