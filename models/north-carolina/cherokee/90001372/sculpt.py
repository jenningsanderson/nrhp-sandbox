#!/usr/bin/env python3
"""Cooper, Robert Lafayette, House (90001372), 109 Campbell St., Murphey.
Evidence: 1889-91 Robert Lafayette Cooper House: two-story wood-frame Queen Anne, roughly rectangular, gable sections projecting from hipped roof, two octagonal cupolas, elaborately decorated porch with octagonal corner section. NPS PDFs placeholders; web extract only, no photos viewed; siding color inference (pale).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 157.0m2, margin 76.6; identity strong. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.9m at 48.9deg, v depth 11.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001372"; NAME='Cooper, Robert Lafayette, House'; GERS="4312fe5b-67fb-4226-a5e9-0ab8cb6b3a37"
ANG=48.85; EAVE=6.8; TOTAL=10.2; W=13.92; D=11.28
U0=-6.96; U1=6.96; V0=-5.64; V1=5.64; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.36, 0.37, 0.4, 1]; ACCENT=[0.22, 0.25, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-84.0304544,35.08713075)
FOOTPRINTS=[{'gersId': '4312fe5b-67fb-4226-a5e9-0ab8cb6b3a37', 'version': 1, 'outline': [[-84.0303575, 35.0871446], [-84.0304513, 35.0872112], [-84.0305513, 35.0871169], [-84.0304575, 35.0870503], [-84.0303575, 35.0871446]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d6c9560f10155c0f282e38d278b4140b96702eaf20155c026ec91bc298b41406b96708df40155c0e63686a5268b4140bf9a0304f30155c0b2cdd776248b41400d6c9560f10155c0f282e38d278b4140",-84.0304544,35.08713075)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.0)
    [s.win(S,t,1.1,1.2,3.3) for t in (0.2,0.45,0.75)]
    [s.win(S,t,1.1,4.2,6.4) for t in (0.2,0.45,0.7,0.9)]
    s.win(S,0.62,1.3,0.2,3.1,'door')
    [s.win(seg,t,1.1,1.3,3.3) for seg in (N,E,Wd) for t in (0.3,0.7)]
    [s.win(seg,t,1.1,4.2,6.4) for seg in (N,E,Wd) for t in (0.3,0.7)]
    # Documented gable sections (plural) projecting from the hipped roof:
    # south and north cross gables through the hip (positions inferred,
    # form in evidence), replacing the single dormer. Gable windows centred
    # on the existing upper-bay rhythm (u=0.7).
    s.roof_gable(-1.5,2.9,V0,CV+0.6,EAVE,9.7,axis='v')
    s.roof_gable(-1.5,2.9,CV-0.6,V1,EAVE,9.7,axis='v')
    s.win(S,(U1-0.7)/W,0.9,7.3,8.8)
    s.win(N,(0.7-U0)/W,0.9,7.3,8.8)
    # Two documented octagonal cupolas, integrated on curb + cornice rather
    # than capped cylinders sitting on the hip slope.
    for cu in (U0+3.2,U1-3.2):
        cv=V1-3.2
        s.box(cu-1.0,cu+1.0,cv-1.0,cv+1.0,8.55,9.05,mat='roof')   # curb flashing into hip
        s.cyl(cu,cv,1.05,9.05,10.3,mat='wall',seg=8)              # octagonal drum
        s.cyl(cu,cv,1.25,10.3,10.45,mat='trim',seg=8)             # cornice
        s.cone(cu,cv,1.45,10.45,11.4,mat='roof',seg=8)            # cap
        s.cyl(cu,cv,0.07,11.4,11.65,mat='accent',seg=8)           # finial
    # Elaborately decorated porch with octagonal corner section: open
    # corner (deck, columns, railing, octagonal hipped roof), not a solid
    # cylinder blocking the porch.
    s.box(U0,U1-1.2,V0-1.9,V0,3.4,3.7,mat='roof')  # porch roof, ends at corner section
    pc=(U1-0.4,V0-1.2)  # octagonal corner centre, as before
    s.cyl(pc[0],pc[1],1.6,0,0.25,mat='trim',seg=8)               # corner deck
    s.cone(pc[0],pc[1],1.95,3.4,4.35,mat='roof',seg=8)           # octagonal corner roof
    verts=[(pc[0]+1.45*math.cos(math.radians(a)),pc[1]+1.45*math.sin(math.radians(a)))
           for a in (-90,-45,0,45,90)]  # outer octagon vertices, S through E to N
    for vx,vy in verts: s.column(vx,vy,0.25,3.4,0.11)
    for a,b in zip(verts,verts[1:]): s.rail((a,b),0.55,1.15,n=5)
    [s.column(U0+W*t,V0-1.7,0.2,3.4,0.13) for t in (0.06,0.3,0.55,0.8)]
    s.band(U0,U1,V0,V1,6.3,6.8,mat='trim',off=0.1)
    s.chimney(CU,CV,TOTAL-0.6,TOTAL+0.9,0.8)
    s.steps(S,0.62,w=2.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, hip ridge 10.2m, cupolas to ~11.4m inferred two stories; no Overture height.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
