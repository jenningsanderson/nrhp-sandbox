#!/usr/bin/env python3
"""House at 320 West Eighth Street (02000745), 320 W. Eighth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Bungalow/Craftsman native fieldstone house, little over 1000sqft, side-gabled asphalt roof, porch running length of front facade elevated and open on three sides, shed porch roof integral extension of gable, heavy timber posts with caps dividing facade into five bays, wood gable siding/windows. Photo: stone walls, full-width porch under broad roof (later Clip Joint sign not modelled). Front modelled on long -v face per photo form.
MATCH: score 32.4, dist 7.6m, area 161.5m2 incl full porch; no near rival (next 241m away in candidate list). Porch strip within footprint, main stone wall recessed behind posts. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -88.6deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000745"; NAME="House at 320 West Eighth Street"; GERS="0b683e60-4a1e-4a9a-b3fc-c398db5ac6f7"
ANG=-88.6; EAVE=3.4; TOTAL=6.5
WALL=[0.5, 0.42, 0.34]; ROOF=[0.3, 0.28, 0.26]; ACCENT=[0.16, 0.14, 0.12]; TEXTURE="stone"
ANCHOR=(-111.75707997,32.88076693)
FOOTPRINTS=[{'gersId': '0b683e60-4a1e-4a9a-b3fc-c398db5ac6f7', 'version': 2, 'outline': [[-111.7570181, 32.8808296], [-111.7571455, 32.8808269], [-111.7571418, 32.8807043], [-111.7570145, 32.8807069], [-111.7570181, 32.8808296]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b97e0bfc72f05bc0a4ac3a06bf7040401134661275f05bc0f27794efbe704040d05be10275f05bc029f922ebba7040404206f2ec72f05bc0476ef200bb704040b97e0bfc72f05bc0a4ac3a06bf704040",-111.75707997,32.88076693)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-6.8,6.8,-3.4,6.0,3.4)
    s.roof_gable(-6.8,6.8,-3.4,6.0,3.4,5.7,axis='u',over=0.45,gable='trim')  # wood gable siding vs fieldstone walls
#STAGE2
    F=((-6.8,-3.4),(6.8,-3.4)); Bk=((6.8,6.0),(-6.8,6.0)); E=((6.8,-3.4),(6.8,6.0)); Wf=((-6.8,6.0),(-6.8,-3.4))
    for t in (0.38,0.62): s.win(F,t,1.15,0.7,2.8,'door')  # two documented French entry doors
    for t in (0.13,0.87): s.win(F,t,1.2,1.3,2.8)  # 4/1 front windows flanking
    s.win(F,0.5,1.0,1.3,2.8)
    for t in (0.3,0.65): s.win(Bk,t,1.1,1.2,2.7)
    s.win(E,0.5,1.1,1.2,2.7); s.win(Wf,0.5,1.1,1.2,2.7)
#STAGE3
    s.box(-6.8,6.8,-6.0,-3.4,0,0.7,mat='wall')  # elevated stone porch base, attached
    s.roof_shed_v(-6.8,6.8,-6.0,-3.4,2.95,3.65,over=0.35,mat='roof')  # integral shed porch roof
    for u in (-6.4,-3.2,0,3.2,6.4):  # five-bay heavy timber posts
        s.box(u-0.3,u+0.3,-6.15,-5.55,0.7,1.35,mat='wall')
        s.column(u,-5.85,1.35,2.95,0.15)
        s.box(u-0.24,u+0.24,-6.09,-5.61,2.7,2.95,mat='trim')  # column cap
    s.steps(((-6.8,-6.0),(6.8,-6.0)),0.5,w=2.0,top=0.7,n=3)
    # Documented exterior fieldstone chimney on rear facade, through gable roof slope
    s.box(1.9,3.1,5.65,6.75,0,6.2,mat='wall')
    s.box(1.78,3.22,5.55,6.85,6.2,6.35,mat='trim')  # chimney cap
    s.box(2.15,2.85,5.9,6.5,6.35,6.5,mat='accent')  # flue opening read
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.7m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
