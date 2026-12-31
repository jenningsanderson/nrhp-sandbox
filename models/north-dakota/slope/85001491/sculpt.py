#!/usr/bin/env python3
"""H-T Ranch (85001491), Amidon, Slope County, ND.
Evidence: H-T Ranch survives in Shackford ranch house and log long barn, separated by Deep Creek; house 3 stories square 36x36ft basement/35x35ft main, barn 31x62ft10in rectangular; bark-less log walls on sawn posts, mortar chinking, cedar shingle roofs.
Evidence: Shackford two-tiered veranda all but west side, 7ft7in deep, rustic branch-stump posts; hipped roof flared/broad eaves S/E, balustraded deck crown, chimney west, gabled dormers other three sides.
Evidence: Windows: Shackford 1/1 predominate (W2,N4,S5,E dormer1; east front mixed sash flanking doors); barn fixed 2/2 sashes, three 2/2 in east gable, gabled dormers N/S.
Match: Complex: modelled Shackford only, long barn flagged not modelled. Reassigned to local a30b6c81 (91.3m west, 13.7x13.3m square, 182.5m2, height 6.02) by square plan matching 35ft house+veranda and west-of-point/creek position; east elongated 0d910a26 (212m2) read as barn-side candidate and rejected for this model. nd-matches top-5 (159m+) rejected as farther ranch fabric.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 20 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="85001491"; NAME="H-T Ranch"; GERS="a30b6c81-89a4-43dd-8720-7dc933a75b81"
ANG=20; EAVE=7.8; TOTAL=11.4
WALL=[0.35, 0.24, 0.15]; ROOF=[0.4, 0.3, 0.22]; ACCENT=[0.18, 0.14, 0.1]; TEXTURE="clapboard"
ANCHOR=(-103.533191375, 46.4886424)
FOOTPRINTS=[
 {'gersId': 'a30b6c81-89a4-43dd-8720-7dc933a75b81', 'version': 4, 'outline': [[-103.5330774, 46.488607], [-103.5331373, 46.4887201], [-103.5333054, 46.4886778], [-103.5332454, 46.4885647], [-103.5330774, 46.488607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000026cfabf01de259c060cc96ac8a3e4740c7f1e8eb1ee259c0ed3257618e3e4740eff1f8ac21e259c0ffa380fe8c3e4740846f50b120e259c0723dc049893e474026cfabf01de259c060cc96ac8a3e4740",-103.533191375,46.4886424)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-6.7,4.0,-4.35,4.35,0,7.8); s.roof_hip(-6.7,4.0,-4.35,4.35,7.8,10.8,3.2,over=0.9)
    s.band(-6.7,4.0,-4.35,4.35,0,1.1,mat="accent",off=0.06)
    s.box(-6.7,6.7,-6.7,6.7,0.45,0.7,mat="trim"); s.box(-6.7,6.7,-6.7,6.7,3.55,3.8,mat="trim")

    s.win(((4.0,-4.35),(4.0,4.35)),0.5,1.15,0.75,3.1,"door"); s.win(((4.0,-4.35),(4.0,4.35)),0.5,1.15,3.85,6.2,"door")
    for v in (-2.6,2.6):
        s.win(((4.0,-4.35),(4.0,4.35)),(v+4.35)/8.7,1.05,1.35,3.15); s.win(((4.0,-4.35),(4.0,4.35)),(v+4.35)/8.7,1.05,4.45,6.25)
    for u in (-5.2,-2.4,0.4,3.0):
        s.win(((-6.7,4.35),(4.0,4.35)),(u+6.7)/10.7,1.0,1.35,3.15); s.win(((-6.7,4.35),(4.0,4.35)),(u+6.7)/10.7,1.0,4.45,6.25)
    for u in (-5.6,-3.2,-0.8,1.6,3.4):
        s.win(((4.0,-4.35),(-6.7,-4.35)),(4.0-u)/10.7,1.0,1.35,3.15)
    for v in (-2.2,2.2): s.win(((-6.7,4.35),(-6.7,-4.35)),(4.35-v)/8.7,1.0,2.2,4.2)

    for u,v in ((6.45,-6.45),(6.45,0),(6.45,6.45),(0,-6.45),(0,6.45),(-4.5,-6.45),(-4.5,6.45)):
        s.column(u,v,0.7,3.55,r=0.16,mat="accent"); s.column(u,v,3.8,6.55,r=0.16,mat="accent")
    s.roof_shed_v(3.8,6.9,-6.9,6.9,6.9,6.35,over=0.2)
    s.rail(((6.55,-6.55),(6.55,6.55)),3.8,4.75,n=16); s.rail(((6.55,-6.55),(6.55,6.55)),0.7,1.65,n=16)
    s.rail(((-6.55,-6.55),(6.55,-6.55)),3.8,4.75,n=16); s.rail(((6.55,6.55),(-6.55,6.55)),3.8,4.75,n=16)
    s.dormer(2.2,0,"E",7.85,w=1.65,h=1.85,depth=1.9); s.dormer(-1.3,3.3,"N",7.85,w=1.65,h=1.85,depth=1.9); s.dormer(-1.3,-3.3,"S",7.85,w=1.65,h=1.85,depth=1.9)  # stage-5 gabled dormers, 3 sides
    s.chimney(-5.9,0,7.8,11.2,w=1.15,mat="accent")
    for h in (1.35,1.75,2.15,2.55,2.95,3.35,4.45,4.85,5.25,5.65,6.05,6.45,6.85,7.25): s.band(-6.7,4.0,-4.35,4.35,h,h+0.07,mat="trim",off=0.035)  # mortar chinking between dark logs
    s.rail(((-2.2,-2.2),(0.4,-2.2)),10.55,11.4,n=7); s.rail(((0.4,-2.2),(0.4,2.2)),10.55,11.4,n=9)
    s.rail(((0.4,2.2),(-2.2,2.2)),10.55,11.4,n=7); s.rail(((-2.2,2.2),(-2.2,-2.2)),10.55,11.4,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m/hip 10.8m/deck rail 11.4m from 3 stories+photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
