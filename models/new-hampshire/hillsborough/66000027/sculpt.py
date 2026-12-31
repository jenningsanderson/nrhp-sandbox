#!/usr/bin/env python3
"""Pierce, Franklin, Homestead (66000027), 3 mi. W of Hillsborough on NH 31, Hillsborough.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1804 2-story frame/clapboard main block, hipped roof, 2 interior chimneys, paneled center doorways west(front)+south with 5-light transoms/pilasters/entablature/pediment, 12/12 sash with louvered blinds west+south; SE rear 2-story gabled wing 1 chimney 12/6+12/9 sash, small square gable wellhouse south of wing, 1-story shed to broad gable barn. Photo1 west+south elevations + barn west front viewed.
MATCH: assumptive identity_held: polygon-overlap 1.00 but NRHP point 77.1m NE; footprint is merged house+wing+barn complex, no nearer candidate. Chosen GERS bbe1ad50-196f-4915-b637-e8d7cfffe954 v2 score 30.0 dist 77.1m area 321.5m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.94957859624287, 43.116978979024566].
Frame: u at 0deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="66000027"; NAME="Pierce, Franklin, Homestead"; GERS="bbe1ad50-196f-4915-b637-e8d7cfffe954"
ANG=0; EAVE=6.2; TOTAL=8.6
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.12, 0.16, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-71.950200183,43.116297917)
FOOTPRINTS=[{'gersId': 'bbe1ad50-196f-4915-b637-e8d7cfffe954', 'version': 2, 'outline': [[-71.9504665, 43.11628], [-71.9503044, 43.1161836], [-71.9502199, 43.1162593], [-71.9502049, 43.1162503], [-71.9501465, 43.1163026], [-71.95008, 43.1162631], [-71.9499952, 43.1163391], [-71.9500482, 43.1163706], [-71.9501144, 43.1163113], [-71.9501903, 43.1163564], [-71.9502586, 43.1162952], [-71.9503733, 43.1163635], [-71.9504665, 43.11628]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000645c7171d4fc51c0e6965643e28e4540accf8bc9d1fc51c0702aad1adf8e454089a02067d0fc51c08dadb195e18e4540ef7f3628d0fc51c03953324ae18e45402bfa4333cffc51c04ab8eb00e38e45405b25581ccefc51c0a41d92b5e18e4540d9d6aab8ccfc51c07fdf1a33e48e4540ea27f796cdfc51c0a39b583be58e45405bdda0accefc51c0dfd3e649e38e45407edef9eacffc51c014573ac4e48e4540896f7209d1fc51c04557d8c2e28e4540769f88ead2fc51c05b79c9ffe48e4540645c7171d4fc51c0e6965643e28e4540",-71.950200183,43.116297917)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-20,-6,-6.5,6.5,0,6.2); s.roof_hip(-20,-6,-6.5,6.5,6.2,8.6,4.0,over=0.35)
    s.walls(-6,3,-5,4,0,5.4); s.roof_gable(-6,3,-5,4,5.4,7.6,axis='u',over=0.3)
    s.walls(3,5.5,-3,3,0,3.0); s.roof_shed_v(3,5.5,-3,3,3.4,2.9,over=0.2)
    s.walls(5.5,16.5,-4,6.5,0,4.4); s.roof_gable(5.5,16.5,-4,6.5,4.4,7.2,axis='u',over=0.3)
    s.walls(-4,-1,-7.6,-5,0,2.6); s.roof_gable(-4,-1,-7.6,-5,2.6,3.55,axis='u',over=0.22)  # documented square gable wellhouse (stage5, was pyramid)
    W=((-20,-6.5),(-20,6.5)); S=((-6,-6.5),(-20,-6.5)); N=((-20,6.5),(-6,6.5)); E=((-6,6.5),(-6,-6.5))
    for t in (0.2,0.8):
     s.win(W,t,0.95,1.0,3.1); s.win(W,t,0.95,3.9,6.0)
    for t in (0.14,0.32,0.68,0.86):
     s.win(S,t,0.95,1.0,3.1); s.win(S,t,0.95,3.9,6.0)
    for t in (0.2,0.5,0.8):
     s.win(N,t,0.95,1.0,3.1); s.win(N,t,0.95,3.9,6.0)
    s.win(W,0.5,1.15,0.25,2.9,'door'); s.win(S,0.5,1.15,0.25,2.9,'door')
    WS=((-6,-5),(-6,4)); SS=((3,-5),(-6,-5)); NS=((-6,4),(3,4))
    for t in (0.3,0.7):
     s.win(SS,t,0.85,1.0,2.9); s.win(SS,t,0.85,3.6,5.2); s.win(NS,t,0.85,1.0,2.9); s.win(NS,t,0.85,3.6,5.2)
    BW=((5.5,-4),(5.5,6.5)); BS=((16.5,-4),(5.5,-4)); BN=((5.5,6.5),(16.5,6.5))
    s.win(BW,0.5,3.2,0.1,3.6,'door')
    for t in (0.25,0.75): s.win(BS,t,0.9,1.4,3.0); s.win(BN,t,0.9,1.4,3.0)
    s.win(BW,0.5,0.9,4.7,6.1)
    s.band(-20,-6,-6.5,6.5,5.85,6.2,mat='trim',off=0.09)
    s.box(-20.55,-19.95,-1.15,1.15,3.05,3.35,mat='trim'); s.pyramid(-20.35,0,0.45,1.3,3.35,3.95,mat='trim')
    s.box(-14.15,-11.85,-7.05,-6.45,3.05,3.35,mat='trim'); s.pyramid(-13,-6.75,1.3,0.45,3.35,3.95,mat='trim')
    for u in (-20.12,-19.88): s.box(u-0.09,u+0.09,-0.95,0.95,0.25,3.05,mat='trim')  # west door pilasters
    for u in (-13.95,-12.05): s.box(u-0.09,u+0.09,-6.72,-6.48,0.25,3.05,mat='trim')  # south door pilasters
    s.chimney(-16.5,0,7.4,9.3,0.95,mat='accent'); s.chimney(-9.5,0,7.4,9.3,0.95,mat='accent'); s.chimney(-1.5,-0.5,6.6,8.3,0.85,mat='accent')
    s.steps(W,0.5,w=2.0,top=0.3,n=2); s.steps(S,0.5,w=2.0,top=0.3,n=2)
    for u in (-18.6,-15.4,-10.6,-7.4):
     s.box(u-0.28,u+0.28,-6.62,-6.5,1.0,3.1,mat='accent'); s.box(u-0.28,u+0.28,-6.62,-6.5,3.9,6.0,mat='accent')  # louvered blinds, south both floors
    for v in (-5.2,-2.0,2.0,5.2):
     s.box(-20.12,-20.0,v-0.28,v+0.28,1.0,3.1,mat='accent'); s.box(-20.12,-20.0,v-0.28,v+0.28,3.9,6.0,mat='accent')  # blinds, west both floors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
