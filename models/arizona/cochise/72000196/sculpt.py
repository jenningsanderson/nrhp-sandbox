#!/usr/bin/env python3
"""Tombstone Courthouse (72000196), 219 E. Toughnut, Tombstone.
Evidence read/viewed: Two-story red brick cruciform courthouse 76ft wide x 116ft long, white stone quoins/dripstone, dentilled eaves and gable pediments, front porch on four square pillars, one-story cupola/observation tower with mansard roof and gingerbread cresting/widow's walk, chimney in photo. Photo 1 viewed.
MATCH: Named exact 'Tombstone Courthouse' despite NRHP point 152.9m off (point error); area 679.6m2, 39.0x25.1m vs documented 35.4x23.2m convergence. Nearest unnamed rejected. Identity flag: point-error reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 39.0m at -112.3deg, v depth 25.1m, modelled block offset (6.7,0.2) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000196"; NAME='Tombstone Courthouse'; GERS="2d535ff6-f380-4bbf-a343-a1ccc63791cf"
ANG=-112.3; EAVE=7.6; TOTAL=10.8; W=39.0; D=25.1; OX=6.7; OY=0.2
WALL=[0.6, 0.36, 0.29, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-110.06896591,31.71224106)
FOOTPRINTS=[
 {'gersId': '2d535ff6-f380-4bbf-a343-a1ccc63791cf', 'version': 2, 'outline': [[-110.0689155, 31.7123479], [-110.0689813, 31.7123707], [-110.0690044, 31.7123225], [-110.069059, 31.7123414], [-110.0691198, 31.7122142], [-110.0690662, 31.7121957], [-110.0691383, 31.7120449], [-110.0690081, 31.7119999], [-110.0689232, 31.7121774], [-110.0688612, 31.7121559], [-110.0688132, 31.7122563], [-110.06887, 31.712276], [-110.068847, 31.7123242], [-110.0689155, 31.7123479]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000000ac8e1c69845bc0d1df956e5cb63f4047e28a306a845bc0ee201bed5db63f40ed516e916a845bc078b471c45ab63f40a59f70766b845bc03c9688015cb63f40632074756c845bc02ebf78ab53b63f409390a3946b845bc011da177552b63f40ab590cc36c845bc099c8169348b63f402f2af3a06a845bc059411da045b63f40e27bda3c69845bc048f3114251b63f40a77dce3868845bc048275cd94fb63f401ee27a6f67845bc0b6deca6d56b63f403c6bb75d68845bc0c7b94db857b63f40605b3ffd67845bc03d26f7e05ab63f4000ac8e1c69845bc0d1df956e5cb63f40",-110.06896591,31.71224106)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # cruciform: long main block + projecting centre shaft (front +v)
    # stage 5: documented 76ft wide x 116ft long, 40ft shaft, wings project 19ft
    s.walls(OX-17.7,OX+17.7,OY-6.1,OY+6.1,0,EAVE)
    s.walls(OX-6.1,OX+6.1,OY-11.6,OY+11.6,0,EAVE)
    s.roof_gable(OX-17.7,OX+17.7,OY-6.1,OY+6.1,EAVE,TOTAL-0.7,axis='u',over=0.4)
    s.roof_gable(OX-6.1,OX+6.1,OY-11.6,OY+11.6,EAVE,TOTAL-0.7,axis='v',over=0.4)
    # Stage 2: openings/features on modelled walls
    FF=((OX-6.1,OY+11.6),(OX+6.1,OY+11.6))
    s.win(FF,0.5,1.7,0.25,3.2,'door')
    for t in (0.18,0.82): s.win(FF,t,1.05,1.1,3.3); s.win(FF,t,1.05,4.5,6.9)
    s.win(FF,0.5,1.3,4.5,6.9)
    for seg in (((OX-17.7,OY+6.1),(OX-6.1,OY+6.1)),((OX+6.1,OY+6.1),(OX+17.7,OY+6.1)),
                ((OX+17.7,OY-6.1),(OX+6.1,OY-6.1)),((OX-6.1,OY-6.1),(OX-17.7,OY-6.1))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.05,1.1,3.3); s.win(seg,t,1.05,4.5,6.9)
    for t in (0.25,0.5,0.75):  # rear shaft wall only (was floating on bbox)
        s.win(((OX+6.1,OY-11.6),(OX-6.1,OY-11.6)),t,1.05,1.1,3.3)
        s.win(((OX+6.1,OY-11.6),(OX-6.1,OY-11.6)),t,1.05,4.5,6.9)
    for seg in (((OX-17.7,OY-6.1),(OX-17.7,OY+6.1)),((OX+17.7,OY+6.1),(OX+17.7,OY-6.1))):
        for t in (0.3,0.7): s.win(seg,t,1.05,1.1,3.3); s.win(seg,t,1.05,4.5,6.9)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # front porch attached: deck, four square pillars, flat roof
    s.box(OX-4.2,OX+4.2,OY+11.6,OY+14.6,0,0.45,mat='trim')  # front porch, 4 square pillars
    for u in (-3.7,-1.25,1.25,3.7): s.box(OX+u-0.26,OX+u+0.26,OY+13.9,OY+14.45,0.45,4.1,mat='trim')
    s.box(OX-4.45,OX+4.45,OY+11.6,OY+14.75,4.1,4.5,mat='trim')  # dentated porch cornice
    # stage 5: prominent 1-storey mansard cupola/observation tower at crossing, cresting rail
    s.walls(OX-3.1,OX+3.1,OY-2.6,OY+3.6,TOTAL-1.3,TOTAL+1.9,mat='wall')
    for seg in (((OX-3.1,OY+3.6),(OX+3.1,OY+3.6)),((OX+3.1,OY-2.6),(OX-3.1,OY-2.6)),
                ((OX-3.1,OY-2.6),(OX-3.1,OY+3.6)),((OX+3.1,OY+3.6),(OX+3.1,OY-2.6))):
        for t in (0.28,0.72): s.win(seg,t,0.85,TOTAL-0.5,TOTAL+1.45)
    s.band(OX-3.1,OX+3.1,OY-2.6,OY+3.6,TOTAL+1.75,TOTAL+2.05,mat='trim',off=0.16)
    s.roof_hip(OX-3.1,OX+3.1,OY-2.6,OY+3.6,TOTAL+2.05,TOTAL+4.6,1.9,over=0.4)  # mansard
    s.box(OX-1.35,OX+1.35,OY-0.85,OY+1.85,TOTAL+4.55,TOTAL+4.8,mat='trim')
    s.rail(((OX-1.35,OY+1.85),(OX+1.35,OY+1.85)),TOTAL+4.8,TOTAL+5.45,n=7)  # widow's-walk cresting
    s.rail(((OX+1.35,OY-0.85),(OX-1.35,OY-0.85)),TOTAL+4.8,TOTAL+5.45,n=7)
    s.chimney(OX-13,OY+1,8.6,11.2,0.85)
    s.band(OX-17.7,OX+17.7,OY-6.1,OY+6.1,3.85,4.15,mat='trim',off=0.09)  # dripstone course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
