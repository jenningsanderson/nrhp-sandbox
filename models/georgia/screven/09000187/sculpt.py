#!/usr/bin/env python3
"""Harris-Murrow-Trowell House (09000187), 473 Old Louisville Rd., Oliver.
Evidence: NPS nomination Section 7 + photo captions read; Photos PDF not-digitized placeholder, text-only. Gabled-wing cottage, standing-seam gable roof, clapboard, 6/6 windows, brick piers, partial-width hip porch, square Doric columns, brick ridgeline chimney, attached rear tenant house. MATCH identity_held reassigned: 221m2 axis-aligned T plan; nearest 55m2 rotated candidate rejected as too small. Frame u east, front south -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000187"; NAME="Harris-Murrow-Trowell House"; GERS="1c3f66b9-1101-44fb-860c-780435749936"
ANG=0; EAVE=3.7; TOTAL=6.4
WALL=[0.92, 0.91, 0.87, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.35, 0.25, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-81.53045412,32.51820097)
FOOTPRINTS=[
 {'gersId': '1c3f66b9-1101-44fb-860c-780435749936', 'version': 4, 'outline': [[-81.5304696, 32.5182188], [-81.5305302, 32.5182176], [-81.5305275, 32.5181181], [-81.5303613, 32.5181213], [-81.5303653, 32.518266], [-81.5304708, 32.518264], [-81.5304696, 32.5182188]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006ce1c336f36154c010165ffe5442404095a2f034f46154c0161b4ef4544240403c889d29f46154c09b7ba3b15142404019a48570f16154c0356e7bcc51424040ba9b4c81f16154c07a50508a56424040e95ecc3bf36154c0da588979564240406ce1c336f36154c010165ffe54424040",-81.53045412,32.51820097)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: T-cottage massing -- front gabled wing (east), west rooms, rear tenant house
    for u in (-6.4,-2,2.5,7.8):
        for v in (-8.4,-1,6.4):
            s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,0.55,mat='accent')  # brick piers
    # Stage 5 fix: distinct T-plan -- projecting front gabled wing, recessed lower west rooms
    s.walls(0.5,8.7,-9.2,2.0,0.55,EAVE)
    s.walls(-7.1,0.5,-7.4,2.0,0.55,3.35)
    s.roof_gable(0.5,8.7,-9.2,2.0,EAVE,TOTAL,axis='v',over=0.35)   # front gabled wing
    s.roof_gable(-7.1,0.5,-7.4,2.0,3.35,5.5,axis='u',over=0.35)    # recessed west rooms
    s.walls(-1.6,8.3,2.0,7.2,0.55,3.4)
    s.roof_gable(-1.6,8.3,2.0,7.2,3.4,5.5,axis='u',over=0.3)       # attached tenant house
    # Stage 2: openings per Section 7 elevations (front south, west 2, east 1, north door)
    F=((-7.1,-9.2),(8.7,-9.2)); Wf=((-7.1,2.0),(-7.1,-9.2)); Ef=((8.7,-9.2),(8.7,7.2))
    Nf=((8.3,7.2),(-1.6,7.2))
    s.win(F,0.62,1.35,0.55,3.15,'door')  # entrance, sidelights in stage 3
    s.win(F,0.80,0.95,0.75,3.3); s.win(F,0.95,0.95,0.75,3.3)  # once floor-length porch windows
    s.win(((-7.1,-7.4),(0.5,-7.4)),0.45,0.95,1.25,3.0)  # west-room front window on recessed wall
    for t in (0.3,0.7):
        s.win(Wf,t,0.95,1.25,3.15)
    s.win(Ef,0.28,0.95,1.25,3.15)
    s.win(Nf,0.35,1.05,0.55,2.85,'door')  # north kitchen/deck door
    s.win(Nf,0.75,0.9,1.2,2.9)
    s.win(((8.3,2.0),(8.3,7.2)),0.5,0.9,1.2,2.9)
    # Stage 3: partial-width hip porch, Doric columns/balustrade, sidelights, chimney
    s.box(0.8,8.9,-11.3,-9.2,0.35,0.6,mat='trim')  # porch deck + skirting line
    for u in (1.2,3.6,6.0,8.5):
        s.column(u,-11.0,0.6,3.15,0.13)
    s.roof_hip(0.8,8.9,-11.4,-9.0,3.15,3.95,1.4,over=0.15)  # hip porch roof
    s.rail(((1.2,-11.0),(8.5,-11.0)),0.65,1.45,n=15)
    s.steps(((0.8,-11.3),(8.9,-11.3)),0.5,w=1.7,top=0.6,n=5)  # five wooden steps
    for u in (2.55,4.55):
        s.box(u-0.16,u+0.16,-9.38,-9.2,0.7,3.15,mat='trim')  # sidelight/pilaster strips
    s.band(0.5,8.7,-9.2,2.0,3.45,3.7,mat='trim',off=0.07)  # boxed eaves, gabled wing
    s.band(-7.1,0.5,-7.4,2.0,3.12,3.35,mat='trim',off=0.07)  # boxed eaves, west rooms
    # Stage 5: lattice skirting under raised floor (front + west)
    for u in [x*0.55 for x in range(1,16)]:  # projecting wing only
        s.box(u,u+0.09,-9.28,-9.2,0.05,0.55,mat='accent')
    s.box(0.5,8.7,-9.3,-9.18,0.48,0.58,mat='trim')
    s.chimney(4.6,-1.5,5.2,7.0,0.75,mat='accent')  # brick ridgeline chimney
    s.box(2.6,5.4,7.2,8.3,0.3,0.55,mat='trim')  # small north deck
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total heights from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
