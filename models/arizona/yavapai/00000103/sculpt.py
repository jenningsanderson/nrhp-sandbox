#!/usr/bin/env python3
"""Ash Fork Maintenance Camp #1 (00000103), Old Rte. 66-West end, Ash Fork.
Evidence: Two-story barn-like steel-frame maintenance building: concrete foundation, red Moenkopi sandstone first story, corrugated sheet-metal second story and roof, steel casement windows, large sliding shop doors, metal shed attached east/rear. Photos 1-2 viewed (front gable, 3 large upper windows, central ground door).
MATCH: Nearest named 'Ash Fork Route 66 Gift Shop and Visitor Center' 593m2 is larger than main block (includes attached shed/yard mass); modelled 18x22m main block within it, identity_held merged/oversize. Rejected 366m2 neighbour as unnamed/smaller. GERS f22451d6-bd7f-40ba-a768-f5a1e39fc423 v2 score 29.1 dist 10.9m area 593.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=18m at 180deg, v depth 22m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000103"; NAME='Ash Fork Maintenance Camp #1'; GERS="f22451d6-bd7f-40ba-a768-f5a1e39fc423"
ANG=180; EAVE=6.2; TOTAL=9.2; W=18; D=22; CU=0; CV=0
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.58, 0.6, 0.62, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-112.49204703,35.22284560)
FOOTPRINTS=[{'gersId': 'f22451d6-bd7f-40ba-a768-f5a1e39fc423', 'version': 2, 'outline': [[-112.4919684, 35.222987], [-112.4922171, 35.222915], [-112.4921256, 35.2227042], [-112.491877, 35.2227762], [-112.4919684, 35.222987]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000972a07697c1f5cc0723788d68a9c41400cc2267c801f5cc0d8648d7a889c41408f615ffc7e1f5cc047d73b92819c4140e529abe97a1f5cc0e0a936ee839c4140972a07697c1f5cc0723788d68a9c4140",-112.49204703,35.22284560)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,3.2); s.walls(u0,u1,v0,v1,3.2,EAVE,mat='roof'); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='v',over=0.4,gable='roof')
    # Stage 2 openings/features on modelled walls
    for t in (0.22,0.5,0.78): s.win(F,t,2.9,3.9,5.9)  # three large upper casements dominate front gable
    for t in (0.18,0.82): s.win(F,t,1.6,1.1,2.6)
    s.win(F,0.5,5.2,0.05,3.05,'door')  # large sliding shop door, front centre
    s.box(-3.4,3.4,v1,v1+0.18,3.12,3.32,mat='accent')  # sliding-door track
    s.box(-0.09,0.09,v1,v1+0.16,0.05,3.05,mat='accent')  # sliding-door centre seam
    for t in (0.2,0.45,0.7,0.9):
     s.win(Lf,t,1.5,1.1,2.6); s.win(Lf,t,1.5,4.0,5.6); s.win(Rt,t,1.5,1.1,2.6); s.win(Rt,t,1.5,4.0,5.6)
    s.win(Bk,0.5,3.4,0.1,3.2,'door')
    # Stage 3 materials/refinement
    s.band(u0,u1,v0,v1,3.05,3.25,mat='trim',off=0.08)
    s.box(u1,u1+3.5,v0+3,v1-3,0,3.4,mat='roof')  # attached east metal shed (side in local frame)
    s.roof_shed_u(u1,u1+3.5,v0+3,v1-3,3.9,3.4,over=0.2)
    s.win(((u1,v1-3),(u1+3.5,v1-3)),0.5,2.2,0.1,2.7,'door')  # shed door on its modelled front wall
    s.win(((u1+3.5,v0+3),(u1+3.5,v1-3)),0.5,1.6,1.2,2.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
