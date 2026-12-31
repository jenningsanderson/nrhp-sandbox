#!/usr/bin/env python3
"""Clark-Robidoux House (01000406), 4th St., Wallace, Kansas.
Evidence: NPS nomination Section 7 + Photos PDF viewed (front elevation).
c.1880 centered-gable Gothic Revival house, 43x44 ft, faces south, truncated
hipped main roof with balustraded widow's walk, gables on all elevations each
with 2/2 arched window (south: three gables, larger center with arched triple
window), tongue-and-groove wood siding on stone foundation, one-story center
porch with copper double-ridge roof/balustrade/square posts, flanking one-story
window bays with four segmentally arched 2/2 windows each, rear one-story pent
additions, brick chimney on north ell. Photo: pale siding, patterned shingle
roof, tall arched gable windows.
MATCH: identity_held. Nearest candidate score 12.2, dist 27.8 m, area 213.4 m2,
margin 12.2 over score-0 neighbours 135+ m away; footprint bbox 14.5x15.4 m
converges with documented 13.1x13.4 m house plus rear additions, so chosen by
size/isolation convergence despite score<34 and dist>25 m. Anchor = footprint
ring vertex-mean, never the NRHP point.
Frame: u east-ish (14.1 m) at -1.6 deg, v north (15.0 m), front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000406"; NAME="Clark-Robidoux House"; GERS="670ec3ff-f979-440b-9817-aad658a6cd0d"
ANG=-1.6; EAVE=4.9; TOTAL=8.6; W=13.2; D=13.6  # stage-5: documented 43x44ft main block centred in oversize footprint
WALL=[0.88,0.84,0.74,1]; ROOF=[0.42,0.40,0.38,1]; ACCENT=[0.28,0.38,0.34,1]; TEXTURE="siding"
ANCHOR=(-101.59430915,38.91581805)
FOOTPRINTS=[
 {'gersId':'670ec3ff-f979-440b-9817-aad658a6cd0d','version':2,'outline':[[-101.5943881,38.9158878],[-101.594393,38.9157518],[-101.5942302,38.9157483],[-101.5942253,38.9158843],[-101.5943881,38.9158878]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006ca862740a6659c017e7b9cf3b7543402afeef880a6659c06720e05a37754340ead21ade076659c00def833d377543402c7d8dc9076659c0beb55db23b7543406ca862740a6659c017e7b9cf3b754340",-101.59430915,38.91581805)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# south front (direction west so openings face -v), north, west, east
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def gable(s,u,vface,face,w,hbase,htop,depth,triple=False):
    # stage-5: flush centered gable breaking the eave (face in facade plane)
    sgn=1 if face=="S" else -1
    v1=vface+sgn*depth
    s.walls(u-w/2,u+w/2,min(vface,v1),max(vface,v1),hbase,htop-0.9,sides="EW"+("S" if face=="S" else "N"))
    s.roof_gable(u-w/2,u+w/2,min(vface,v1),max(vface,v1),htop-0.9,htop,axis="v",over=0.18)
    seg=((u+w/2,vface),(u-w/2,vface)) if face=="S" else ((u-w/2,vface),(u+w/2,vface))
    if triple:  # documented arched triple window, centre south gable
        for t in (0.24,0.5,0.76): s.win(seg,t,0.58,hbase+0.3,htop-0.8,"arch")
    else:
        s.win(seg,0.5,w*0.45,hbase+0.25,htop-0.75,"arch")
def gable_ew(s,v,uface,face,w,hbase,htop,depth):
    # flush gable on east/west elevation (documented gables on all elevations)
    sgn=-1 if face=="E" else 1
    u1=uface+sgn*depth
    s.walls(min(uface,u1),max(uface,u1),v-w/2,v+w/2,hbase,htop-0.9,sides="NS"+face)
    s.roof_gable(min(uface,u1),max(uface,u1),v-w/2,v+w/2,htop-0.9,htop,axis="u",over=0.18)
    seg=((uface,v-w/2),(uface,v+w/2)) if face=="E" else ((uface,v+w/2),(uface,v-w/2))
    s.win(seg,0.5,w*0.45,hbase+0.25,htop-0.75,"arch")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (truncated hip, rear pent additions)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,8.15,inset=3.4,over=0.45)
    s.box(-3.4,3.4,-2.6,2.6,8.05,8.25,mat="roof")  # truncated flat / widow's walk deck
    for u0,u1 in ((-W2,-1.2),(1.2,W2)):  # rear one-story pent additions inside footprint
        s.box(u0,u1,D2-2.6,D2,0,3.0,mat="wall")
        s.roof_shed_v(u0,u1,D2-2.6,D2,3.45,3.0,over=0.15)
    # STAGE2
    # Stage 2: openings/features -- south porch + bays, arched windows, gables
    for u0,u1 in ((-6.0,-2.3),(2.3,6.0)):  # flanking one-story window bays
        s.box(u0,u1,-D2-0.85,-D2,0,3.05,mat="wall")
        s.roof_shed_v(u0,u1,-D2-0.85,-D2,3.0,3.55,over=0.15,mat="accent")  # copper bay roof
        seg=((u1,-D2-0.85),(u0,-D2-0.85))
        s.win(seg,0.32,0.85,0.95,2.65); s.win(seg,0.68,0.85,0.95,2.65)
    s.win(F,0.5,1.15,0.15,2.75,"door")  # front door under porch
    for t in (0.18,0.38,0.62,0.82):
        s.win(Lf,t,0.9,1.0,2.7); s.win(Lf,t,0.9,3.35,4.65)
        s.win(Rt,t,0.9,1.0,2.7); s.win(Rt,t,0.9,3.35,4.65)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,0.9,3.35,4.65)
    s.win(Bk,0.5,1.05,0.15,2.6,"door")
    gable(s,-4.1,-D2,"S",2.6,4.15,7.7,3.0)
    gable(s,0,-D2,"S",3.4,4.05,8.05,3.3,triple=True)  # larger centre, arched triple window
    gable(s,4.1,-D2,"S",2.6,4.15,7.7,3.0)
    gable(s,0,D2,"N",2.6,4.15,7.7,3.0)
    gable_ew(s,0,W2,"E",2.6,4.15,7.7,3.0)
    gable_ew(s,0,-W2,"W",2.6,4.15,7.7,3.0)
    # STAGE3
    # Stage 3: materials/refinement -- porch, balustrades, foundation, chimney
    s.band(-W2,W2,-D2,D2,0,0.55,mat="accent",off=0.07)  # stone foundation band
    s.box(-1.9,1.9,-D2-1.7,-D2,3.15,3.38,mat="accent")  # copper porch roof
    s.box(-1.9,1.9,-D2-1.7,-D2,0,0.22,mat="trim")  # porch deck
    for u in (-1.7,-0.58,0.58,1.7):
        s.column(u,-D2-1.55,0.22,3.15,0.11,mat="trim")
    s.rail(((1.8,-D2-1.62),(-1.8,-D2-1.62)),0.35,1.05,n=13)  # porch balustrade (gap at steps ignored)
    s.rail(((1.8,-D2-1.62),(-1.8,-D2-1.62)),3.38,4.25,n=13)  # balustrade above porch
    s.rail(((-3.3,-2.5),(3.3,-2.5)),8.25,8.95,n=15)  # widow's walk, south
    s.rail(((3.3,2.5),(-3.3,2.5)),8.25,8.95,n=15)
    s.rail(((-3.3,2.5),(-3.3,-2.5)),8.25,8.95,n=11)
    s.rail(((3.3,-2.5),(3.3,2.5)),8.25,8.95,n=11)
    s.chimney(-4.6,D2-1.4,3.2,6.4,0.7,mat="roof")  # brick (warm roof mat, palette limit)  # brick chimney, north ell
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 8.6m (widow's walk rail) from photo proportion vs 43x44ft plan; Overture height 4.29m not used (below documented two-level form).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
