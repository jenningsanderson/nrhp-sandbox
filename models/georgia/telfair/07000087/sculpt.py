#!/usr/bin/env python3
"""McRae, Max and Emma Sue, House (07000087), 405 S. Second Ave., McRae.
Evidence: 1897 two-story frame Neoclassical Revival house, weatherboard, brick foundation raised ~3ft, monumental two-story front portico (4 square stucco-over-brick columns + pilasters, dentil entablature), one-story side porches each side, hip roof with dormers, interior corbelled chimneys, symmetrical front, central door with Doric surround/transom/balcony above, tripartite 1/1 windows flanking entry, French doors to balcony, 1970s two-story rear addition. Photos 1-2 viewed (front). Shed/garage/pool not modelled.
MATCH: REASSIGNED identity_held: nearest candidate 5bfcad80 (score22.8,17.2m,423m2) rejected; chosen f992ad15 score16.6 dist23.4m area453.7m2 because its centroid (-82.90038,32.06473) matches published house coordinates 32.06472,-82.90028 and footprint includes main block+side porches+rear addition; NRHP point is offset north. Margin small, identity flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -80deg, footprint u -13.7..16.9m v -16.6..9.0m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000087"; NAME='McRae, Max and Emma Sue, House'; GERS="f992ad15-af42-49f2-9e97-934360740939"
ANG=-80; EAVE=7.6; TOTAL=10.4; W=30.6; D=25.6
U0=-13.71; U1=16.92; V0=-16.65; V1=8.99
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-82.90039033,32.06472465)
FOOTPRINTS=[
 {'gersId': 'f992ad15-af42-49f2-9e97-934360740939', 'version': 4, 'outline': [[-82.9003, 32.0647557], [-82.9003376, 32.0647603], [-82.9003215, 32.0648057], [-82.9004771, 32.0648375], [-82.9005468, 32.0646148], [-82.900359, 32.0645739], [-82.9003, 32.0647557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000af25e4839eb954c063dd2eea49084040fcd698219fb954c0224ac5104a084040af9811de9eb954c0150c9d8d4b08404001d3b36aa1b954c0f7065f984c0840401ea10b8fa2b954c0366b3a4c4508404031ea5a7b9fb954c06c5622f543084040af25e4839eb954c063dd2eea49084040",-82.90039033,32.06472465)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main block, rear addition, portico/side porches
    s.walls(-11,5,-5,6,0,7.6); s.roof_hip(-11,5,-5,6,7.6,10.4,4.2,over=0.45)
    s.walls(5,15,-15,-4,0,6.8); s.roof_hip(5,15,-15,-4,6.8,9.0,3.4,over=0.35)
    s.box(-9,3,5.8,9.2,7.15,7.85,mat='trim')
    for u in (-8.2,-4.6,-1.0,2.2): s.box(u-0.32,u+0.32,8.25,8.9,0.7,7.15,mat='trim')
    s.box(-13.6,-11,-3,5,3.5,3.85,mat='roof'); s.box(5,7.4,-3,4,3.5,3.85,mat='roof')
    for v in (-2.6,0.8,4.4): s.column(-13.2,v,0.6,3.5,0.17); s.column(7.0,v-0.4,0.6,3.5,0.17)
    # Stage 2: openings
    F=((-11,6),(5,6)); Bk=((5,-5),(-11,-5)); Lf=((-11,-5),(-11,6)); Rt=((5,6),(5,-5))
    s.win(F,0.5,1.5,0.7,3.3,'door'); s.win(F,0.5,1.6,4.2,6.9,'door')
    for t in (0.18,0.82): s.win(F,t,2.3,1.1,3.6); s.win(F,t,1.1,4.4,6.9)
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,1.0,1.2,3.5); s.win(Lf,t,1.0,4.5,6.9)
        s.win(Rt,t,1.0,1.2,3.5); s.win(Rt,t,1.0,4.5,6.9)
        s.win(Bk,t,1.0,1.2,3.5); s.win(Bk,t,1.0,4.5,6.9)
    A=((5,-4),(15,-4))
    for t in (0.3,0.7): s.win(A,t,1.2,1.1,3.2); s.win(A,t,1.2,4.1,6.1)
    # Stage 3: refinement
    s.band(-11,5,-5,6,7.25,7.6,mat='trim',off=0.09); s.band(-11,5,-5,6,0,0.7,mat='accent',off=0.08)
    s.box(-4.4,-1.6,6,7.5,3.85,4.05,mat='trim'); s.rail(((-4.4,7.45),(-1.6,7.45)),4.05,4.95,n=7)
    s.dormer(-7,5.2,'N',7.9,w=1.6,h=1.7,depth=1.6); s.dormer(1,5.2,'N',7.9,w=1.6,h=1.7,depth=1.6)
    s.chimney(-6,-1,8.6,10.7,0.8); s.chimney(1,-2,8.6,10.7,0.8)
    s.steps(F,0.5,w=2.6,top=0.7,n=3)
    # Stage 5 fix: legible symmetrical front + fenestrated rear addition (identity/GERS unchanged, identity_held)
    for cx in (-8.12,2.12):  # tripartite groups flanking entry (front wall v=6, centres u=-8.12/2.12)
        s.box(cx-1.35,cx+1.35,5.96,6.04,0.95,3.85,mat='trim')
        for du in (-0.82,0,0.82): s.win(((-11,6),(5,6)),(cx+du+11)/16,0.62,1.15,3.6)
        s.box(cx-0.85,cx+0.85,5.96,6.04,4.25,7.05,mat='trim')
        s.win(((-11,6),(5,6)),(cx+11)/16,1.25,4.4,6.9)
    s.box(-4.35,-1.65,5.96,6.04,0.55,3.85,mat='trim'); s.win(F,0.5,1.9,0.7,3.55,'door')  # central door+transom surround
    s.box(-4.35,-1.65,5.96,6.04,4.05,7.05,mat='trim'); s.win(F,0.5,1.85,4.2,6.9,'door')  # French doors to balcony
    s.box(-9.3,3.3,5.7,9.35,7.85,8.2,mat='trim')  # deeper dentil entablature cap
    for i in range(16): s.box(-9.0+i*0.8,-8.65+i*0.8,9.15,9.4,7.55,7.9,mat='trim')
    s.rail(((-4.4,7.45),(-1.6,7.45)),4.05,5.05,n=11)
    for seg in (((15,-15),(15,-4)),((15,-15),(5,-15)),((5,-15),(5,-4))):  # rear addition elevations, regular rhythm
        for t in (0.22,0.5,0.78): s.win(seg,t,1.25,1.05,3.35); s.win(seg,t,1.25,4.0,6.25)
    s.band(5,15,-15,-4,3.55,3.8,mat='trim',off=0.09); s.band(5,15,-15,-4,0,0.7,mat='accent',off=0.08)
    s.box(-13.7,-10.9,-3.2,5.2,3.85,4.15,mat='trim'); s.box(4.9,7.5,-3.2,4.2,3.85,4.15,mat='trim')  # side-porch entablatures
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.4m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
