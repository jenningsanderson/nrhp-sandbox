#!/usr/bin/env python3
"""Scott City County Jail, (Old) (02000486), 125 W. 2nd St., Waldron.
Evidence: 1908 two-story block-and-native-stone jail (later WPA library, now museum), continuous stone foundation, flat concrete roof, stone dentil work near roofline, painted exterior. North front: single entry with sidelights, 3/3 double-hung window west, two double-hung windows second story. West: one first-story and one central second-story double-hung. East identical to west with 6/6 windows both stories. South: ribbon of three 6/6 windows plus single near southeast corner, second story ribbon of three plus single. Photos: north, west, south/east elevations viewed in Text PDF; Photos PDF is a placeholder image.
MATCH: Chosen score 50.2, dist 3.2 m, area 389 m2, name 'Scott County Museum of History' convergence, margin 20.6 over 713 m2 neighbour. 16.4x23.7 m rectangle; text says fundamentally square plan, footprint is rectangular - flagged.
Frame: u width 16.4 m at -1.5 deg, v depth 23.7 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000486"; NAME="Scott City County Jail, (Old)"; GERS="05341f98-0a06-445f-ae02-b05d03580f78"
ANG=-1.5; EAVE=7.6; TOTAL=8.0; W=16.4; D=23.7
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.45, 0.45, 0.44, 1]; ACCENT=[0.25, 0.27, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-94.0916918,34.8992625)
FOOTPRINTS=[{'gersId': '05341f98-0a06-445f-ae02-b05d03580f78', 'version': 2, 'outline': [[-94.0915986, 34.8991573], [-94.0916055, 34.8993716], [-94.0917851, 34.8993677], [-94.0917782, 34.8991534], [-94.0915986, 34.8991573]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000d75fc0dc8557c0d6ba1e96177341408fa850dddc8557c0c179cc9b1e734140a5b09ccedf8557c0144a157b1e73414016dfabb1df8557c02a8b67751773414000d75fc0dc8557c0d6ba1e9617734140",-94.0916918,34.8992625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.5,1.3,0.2,2.7,'door'); s.win(F,0.22,1.0,1.0,2.8); s.win(F,0.38,1.0,4.4,6.4); s.win(F,0.62,1.0,4.4,6.4)
    for t in (0.3,0.5,0.7): s.win(Bk,t,1.0,1.0,2.9); s.win(Bk,t,1.0,4.4,6.4)
    s.win(Bk,0.9,1.0,1.0,2.9); s.win(Bk,0.9,1.0,4.4,6.4)
    s.win(Lf,0.45,1.0,1.0,2.9); s.win(Lf,0.5,1.0,4.4,6.4)
    s.win(Rt,0.45,1.0,1.0,2.9); s.win(Rt,0.5,1.0,4.4,6.4)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,7.15,7.45,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.08)
    s.steps(F,0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6 m/total 8.0 m from two-story form and photo proportion; Overture height 7.95 m corroborates.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
