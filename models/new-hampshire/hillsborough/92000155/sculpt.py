#!/usr/bin/env python3
"""Chase, Amos, House and Mill (92000155), NH 114 W side, 1/8 mi. S of jct. with NH 77, Weare.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
House c.1836 Greek Revival 2.5-story frame, rectangular, gable asphalt roof, 2 interior white brick chimneys, 2 pedimented dormers 6/6 each slope, clapboard, 6/6 sash w/ blinds, corner pilasters, two identical entrances granite steps classical architrave sidelights, gable elevation 5 bays pedimented 2 gable windows, long elevation 2+5 bays, rear 2 one-story ells granite foundations. Mill c.1849 2-story flat-roof frame building behind/west by river is second contributing building on separate footprint ca62fa75, not in matched GERS.
MATCH: confident footprint (point-in, score 90) but complex/merged blob: matched footprint is Chase House + rear ells; mill is separate candidate ca62fa75 west (28m, 127m2) not modeled, flagged. GERS 82b55c80-e825-43a8-a068-96a328d1cb67 v4 score 90.0 dist 0.0m area 283.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 35deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="92000155"; NAME="Chase, Amos, House and Mill"; GERS="82b55c80-e825-43a8-a068-96a328d1cb67"
ANG=35; EAVE=6.9; TOTAL=10.3
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.16, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-71.749941800,43.108858700)
FOOTPRINTS=[
 {'gersId': '82b55c80-e825-43a8-a068-96a328d1cb67', 'version': 4, 'outline': [[-71.749804, 43.108888], [-71.749843, 43.108977], [-71.750096, 43.108919], [-71.750054, 43.108823], [-71.75003, 43.108828], [-71.750011, 43.108784], [-71.749913, 43.108806], [-71.749927, 43.108838], [-71.749866, 43.108852], [-71.749874, 43.108872], [-71.749804, 43.108888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003d9aeac9fcef51c0a376bf0af08d45409c887e6dfdef51c0138255f5f28d45401137a79201f051c0de74cb0ef18d4540fa0e7ee200f051c0bc067de9ed8d45403541d47d00f051c0ce716e13ee8d4540fa28232e00f051c0fe2955a2ec8d454019761893feef51c0e6cde15aed8d4540cbd8d0cdfeef51c0f1475167ee8d45407898f6cdfdef51c0560dc2dcee8d4540ba8784effdef51c09db98784ef8d45403d9aeac9fcef51c0a376bf0af08d4540",-71.749941800,43.108858700)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-1,11,-4.5,5.5,0,6.9)  # main house block in NE part of merged footprint blob
    s.roof_gable(-1,11,-4.5,5.5,6.9,10.3,axis='u',over=0.35)
    s.walls(-9.5,-1,-3,2.5,0,3.4)  # longer rear ell (SW)
    s.roof_gable(-9.5,-1,-3,2.5,3.4,5.2,axis='u',over=0.25)
    s.walls(-7,-1,2.5,7,0,3.2)  # second rear ell
    s.roof_shed_v(-7,-1,2.5,7,4.4,3.2,over=0.2)

    Gf=((11,5.5),(11,-4.5)); Lf=((-1,-4.5),(11,-4.5)); Nf=((11,5.5),(-1,5.5)); Bk=((-1,5.5),(-1,-4.5))
    for t in (0.18,0.38,0.62,0.82):
        s.win(Gf,t,0.9,1.0,3.1); s.win(Gf,t,0.9,4.1,6.3)
    s.win(Gf,0.5,1.15,0.1,3.0,'door')
    for t in (0.35,0.65): s.win(Gf,t,0.8,7.4,9.0)
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(Lf,t,0.9,1.0,3.1); s.win(Lf,t,0.9,4.1,6.3)
    s.win(Lf,0.48,1.1,0.1,3.0,'door')
    for t in (0.2,0.45,0.7,0.9):
        s.win(Nf,t,0.9,1.0,3.1); s.win(Nf,t,0.9,4.1,6.3)
    EF=((-1,-3),(-9.5,-3))
    for t in (0.25,0.55,0.85): s.win(EF,t,0.85,0.9,2.7)

    s.dormer(2.5,-3.6,'S',7.6,w=1.3,h=1.6,depth=1.8)
    s.dormer(7.5,-3.6,'S',7.6,w=1.3,h=1.6,depth=1.8)
    s.dormer(2.5,4.6,'N',7.6,w=1.3,h=1.6,depth=1.8)
    s.dormer(7.5,4.6,'N',7.6,w=1.3,h=1.6,depth=1.8)
    s.chimney(1.5,0.5,8.8,11.2,w=0.85,mat='trim')
    s.chimney(8.5,0.5,8.8,11.2,w=0.85,mat='trim')
    for u,v in ((-1,-4.5),(11,-4.5),(11,5.5),(-1,5.5)):
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,6.9,mat='trim')  # corner pilasters
    s.band(-1,11,-4.5,5.5,0,0.6,mat='accent',off=0.05)
    s.steps(Gf,0.5,w=1.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9/total 10.3m: 2.5-story Greek Revival form + photo; Overture height 4.2m rejected as ML blob underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
