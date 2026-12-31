#!/usr/bin/env python3
"""Poteau Work Center (93001094), Poteau Work Center Access Rd., off AR 80, Waldron.
Evidence: c.1939 CCC two-story wood-frame rectangular work center / repair shop, large gabled roof running east-west covered with composition shingles, corresponding garage doors on northern and southern sides, multiple window sets on all sides (no original windows remain), brick enclosed flue on west end, novelty siding, concrete foundation, asphalt roof material listed. Section 7 text read; exterior photos are inside Text PDF, Photos PDF placeholder - bay counts inferred from shop function, flagged.
MATCH: Chosen score 90.0 point-in-footprint, area 206 m2, margin 70.9. 19.7x10.4 m rectangle, long axis -24 deg; gable ridge along long axis.
Frame: u width 19.7 m at -24.0 deg, v depth 10.4 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93001094"; NAME="Poteau Work Center"; GERS="93287cca-9cb9-440c-aa42-bd53a861ed0d"
ANG=-24.0; EAVE=5.6; TOTAL=8.2; W=19.7; D=10.4
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.0686211,34.8944713)
FOOTPRINTS=[{'gersId': '93287cca-9cb9-440c-aa42-bd53a861ed0d', 'version': 4, 'outline': [[-94.0687434, 34.8944645], [-94.0685459, 34.894392], [-94.0684989, 34.8944781], [-94.0686963, 34.8945506], [-94.0687434, 34.8944645]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000037b4b74a668457c06c770fd07d72414098b1570e638457c0ebe6e26f7b724140f7d33549628457c07e3e25427e724140cc762a85658457c000cf51a28072414037b4b74a668457c06c770fd07d724140",-94.0686211,34.8944713)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.5,3.4,0.1,3.4,'door'); s.win(Bk,0.5,3.4,0.1,3.4,'door')
    for t in (0.14,0.3,0.7,0.86): s.win(F,t,1.1,1.2,2.9); s.win(Bk,t,1.1,1.2,2.9)
    for t in (0.2,0.4,0.6,0.8): s.win(F,t,1.0,4.0,5.2); s.win(Bk,t,1.0,4.0,5.2)
    for seg in (Lf,Rt):
     s.win(seg,0.35,1.0,1.2,2.9); s.win(seg,0.65,1.0,4.0,5.2)
    # Stage 3: materials/refinement
    s.box(-W2-0.55,-W2+0.15,-0.55,0.55,0,8.6,mat='accent')
    s.band(-W2,W2,-D2,D2,0,0.4,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6 m/ridge 8.2 m from two-story shop form; Overture height 4.0 m appears low for two stories and was not used.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
