#!/usr/bin/env python3
"""Michael Reade House (80000314), 43 Main St., Dover.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
c.1780 central-chimney frame dwelling 2.5 stories, five-bay facade central doorway with late-19th-c. hood, 2/2 sash, side-gable roof, clapboard; rear shed wing removed. Photo viewed: white clapboard, 5-bay front, flat hood on brackets, raised entry steps, gable side with 2 windows.
MATCH: REJECTED tranche top d7141912 'Chapel + Main' 434.8 m2/84 m and nearer f3f0910d/d873fbc8 (no address convergence, oversize). Reassigned to b8f66163 (in Sawyer tranche candidates) named 'In Motion Chiropractic', whose published address is 43 Main St = Reade House address; plan 12.3x10.4 m house scale. identity_held: reassignment beyond this ref's candidate list, address-verified.
Anchor = footprint ring vertex-mean (-70.8722082,43.1966840), never NRHP point.
Frame: u at -55.9 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000314"; NAME="Michael Reade House"; GERS="b8f66163-f269-45ea-a1c7-6fa747b1c898"
ANG=-55.9; EAVE=6.2; TOTAL=8.9
WALL=[0.93, 0.92, 0.87, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.25, 0.26, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8722082,43.1966840)
FOOTPRINTS=[{'gersId': 'b8f66163-f269-45ea-a1c7-6fa747b1c898', 'version': 2, 'outline': [[-70.8723043, 43.1967037], [-70.8722191, 43.1966117], [-70.8721122, 43.1966643], [-70.8721974, 43.1967563], [-70.8723043, 43.1967037]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000402a6ad5d3b751c048403b962d994540945c0f70d2b751c067c17a922a994540545cb0afd0b751c03765b84b2c994540002a0b15d2b751c017e4784f2f994540402a6ad5d3b751c048403b962d994540",-70.8722082,43.1966840)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-5.2,5.2,0,EAVE)
    s.roof_gable(-6.1,6.1,-5.2,5.2,EAVE,TOTAL,axis='u',over=0.35)
    F=((-6.1,5.2),(6.1,5.2)); Bk=((6.1,-5.2),(-6.1,-5.2)); Lf=((-6.1,-5.2),(-6.1,5.2)); Rt=((6.1,5.2),(6.1,-5.2))
    for u in (-4.8,-2.4,2.4,4.8):
        s.win(F,(u+6.1)/12.2,0.9,1.15,3.15); s.win(F,(u+6.1)/12.2,0.9,3.9,5.8)
    s.win(F,0.5,0.9,3.9,5.8); s.win(F,0.5,1.15,0.7,3.1,'door')
    for seg in (Lf,Rt):
        for t in (0.28,0.72):
            s.win(seg,t,0.85,1.15,3.0); s.win(seg,t,0.85,3.9,5.7)
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,0.9,1.15,3.1); s.win(Bk,t,0.9,3.9,5.8)
    s.box(-1.25,1.25,5.2,6.15,3.25,3.5,mat='trim')
    s.brackets(((-1.25,6.1),(1.25,6.1)),3.25,n=4)
    s.steps(F,0.5,w=2.0,top=0.7,n=4)
    s.chimney(0,0,7.6,TOTAL+0.9,w=1.0)
    s.band(-6.1,6.1,-5.2,5.2,0,0.65,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.9m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
