#!/usr/bin/env python3
"""New Durham Town Hall (80000313), Main St. and Ridge Rd., New Durham.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
1908 Italianate/Colonial Revival, rectangular wood frame clapboard main block 38x63 ft, hipped roof bracketed eaves granite foundation, north entry double doors recessed, transom, triangular pediment hood on scroll brackets, paired 1/1 above, denticular frieze, east/west elevations six windows (2nd transom lights, 1st string course), gable dormers N/E/W paired windows, NE corner 5.5-ft-square four-level clock/bell tower pilasters, louvered bell level, hipped roof cross gables circular clock faces, 6-ft weathervane, tall narrow tower windows; rear ell/vault addition and non-contributing fire station/shed not modelled. Photo viewed: white hall, tower left of front, dark hip roof, dormer, pediment hood.
MATCH: Top candidate 3c6d4bf5 name exactly 'New Durham Town Hall' dist 87.1 m (NRHP point offset SW), plan 19.5x12.4 m vs nomination 19.2x11.6 m main block: name+size convergence, confident. Rejected b95e68f6 550 m2 nearer footprint (fire-station scale, no name).
Anchor = footprint ring vertex-mean (-71.1639182,43.4347020), never NRHP point.
Frame: u at 62.2 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000313"; NAME="New Durham Town Hall"; GERS="3c6d4bf5-3872-4fca-aa48-aae5c898037b"
ANG=62.2; EAVE=7.2; TOTAL=16.5
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.18, 0.19, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1639182,43.4347020)
FOOTPRINTS=[{'gersId': '3c6d4bf5-3872-4fca-aa48-aae5c898037b', 'version': 2, 'outline': [[-71.1637941, 43.4347538], [-71.1639301, 43.4348056], [-71.1640424, 43.4346503], [-71.1639064, 43.4345984], [-71.1637941, 43.4347538]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c7b13f9a7bca51c0e7673403a6b745401f95acd47dca51c00f0fbcb5a7b7454012cab1ab7fca51c02ad9fb9ea2b74540bae644717dca51c06c729deba0b74540c7b13f9a7bca51c0e7673403a6b74540",-71.1639182,43.4347020)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.7,9.7,-6.2,6.2,0,EAVE)
    s.roof_hip(-9.7,9.7,-6.2,6.2,EAVE,10.2,3.4,over=0.45)
    s.walls(6.2,9.7,-6.2,-2.9,0,12.6)
    s.roof_hip(6.2,9.7,-6.2,-2.9,12.6,15.4,1.2,over=0.35)
    F=((9.7,-2.9),(9.7,6.2)); Bk=((-9.7,6.2),(-9.7,-6.2)); W=((-9.7,-6.2),(9.7,-6.2)); E=((9.7,6.2),(-9.7,6.2))
    s.win(F,0.5,1.7,0.45,3.1,'door')
    for t in (0.38,0.62): s.win(F,t,0.85,4.2,6.3)
    s.win(F,0.88,0.9,1.2,3.2); s.win(F,0.88,0.9,4.2,6.3)
    for seg in (W,E):
        for t in (0.14,0.36,0.58,0.8):
            s.win(seg,t,0.9,1.2,3.2); s.win(seg,t,0.9,4.2,6.3)
    for t in (0.3,0.7):
        s.win(Bk,t,0.9,1.2,3.2); s.win(Bk,t,0.9,4.2,6.3)
    for h in (1.6,4.6,7.6,10.2):
        s.win(((9.7,-6.2),(9.7,-2.9)),0.5,0.8,h,h+1.9)
        s.win(((6.2,-6.2),(9.7,-6.2)),0.5,0.8,h,h+1.9)
    s.win(((9.7,-6.2),(9.7,-2.9)),0.5,1.7,12.9,14.6,'disc')
    s.win(((6.2,-6.2),(9.7,-6.2)),0.5,1.7,12.9,14.6,'disc')
    s.box(9.7,10.55,-0.1,3.4,3.35,3.65,mat='trim')
    s.brackets(((10.5,-0.1),(10.5,3.4)),3.35,n=4)
    s.steps(F,0.5,w=2.4,top=0.45,n=3)
    s.band(-9.7,9.7,-6.2,6.2,6.75,7.2,mat='trim',off=0.12)
    s.brackets(((9.7,-6.55),( -9.7,-6.55)),7.15,n=12)
    s.dormer(8.6,1.6,'E',7.5,w=2.0,h=1.6,depth=1.6)
    s.dormer(0,-5.2,'W',7.5,w=2.0,h=1.6,depth=1.6)
    s.dormer(0,5.2,'E',7.5,w=2.0,h=1.6,depth=1.6)
    s.cone(7.95,-4.55,0.09,15.3,16.5,mat='accent',seg=6)
    s.band(-9.7,9.7,-6.2,6.2,0,0.5,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 16.5m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
