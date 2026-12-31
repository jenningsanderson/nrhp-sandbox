#!/usr/bin/env python3
"""Shafer Barn (09000195), Co. Rd. 50S, Hoxie vicinity, Sheridan County, Kansas.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder
only), photo log + site-plan sketch in Text PDF. 1920 gambrel-roof barn,
2-1/2-story frame on poured concrete foundation, faces west, east of farmhouse;
horizontal drop siding painted red, windows/trim white, metal roof (1980s,
over earlier corrugated metal/wood shingle); original one-story concrete shed
bay on north side extending east beyond main barn as loafing shed, open on
south at east extension; sliding doors center of west and east facades, hay
door + gabled hay hood on west, 2/2 window in ladies' toilet on west facade,
four four-light windows along south side, haymow windows four-light/4/4,
small hinged door upper east facade.
MATCH: identity_held (assumptive). Nearest candidate score 24.7, dist 15.3 m,
area 277.5 m2, margin 24.7 over score-0 neighbours (54.8 m shed-size, 192.6 m);
stepped footprint bbox 30.3x10.9 m matches main barn plus north shed extending
east, isolated farmstead east of house per nomination. Anchor = footprint
ring vertex-mean, never the NRHP point.
Frame: u east, v north; main barn u[-16.6,3.3] v[-4.5,3.9], north shed strip
v[3.9,6.1] extending to u=13.4. West gable facade at u=-16.6.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000195"; NAME="Shafer Barn"; GERS="e145101c-63ae-4877-9cfc-33d91098e841"
ANG=0.0; EAVE=4.4; TOTAL=9.2
WALL=[0.50,0.18,0.13,1]; ROOF=[0.60,0.62,0.63,1]; ACCENT=[0.88,0.87,0.82,1]; TEXTURE="siding"
ANCHOR=(-100.28837667,39.2945415)
FOOTPRINTS=[
 {'gersId':'e145101c-63ae-4877-9cfc-33d91098e841','version':4,'outline':[[-100.288568,39.294598],[-100.288572,39.294505],[-100.288339,39.294499],[-100.288338,39.29453],[-100.288223,39.294527],[-100.28822,39.29459],[-100.288568,39.294598]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000004abeae5771259c0c7bb2363b5a54340a5a2b1f6771259c016c1ff56b2a5434053ca6b25741259c034daaa24b2a543406b0c3a21741259c06fd8b628b3a543401fbde13e721259c0fe648c0fb3a5434066834c32721259c044dd0720b5a5434004abeae5771259c0c7bb2363b5a54340",-100.28837667,39.2945415)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-16.6,3.3,-4.5,3.9   # main barn
VC=(V0+V1)/2
Wf=((U0,V1),(U0,V0)); Ef=((U1,V0),(U1,V1)); Sf=((U1,V0),(U0,V0)); Nf=((U0,V1),(U1,V1))
def gambrel(s):
    # steep lower slopes eave->knuckle, shallow upper slopes to ridge; gable ends
    kn_h,kn_in=7.1,1.55; ov=0.35
    for sgn in (-1,1):
        ve=VC+sgn*(V1-V0)/2; vk=VC+sgn*((V1-V0)/2-kn_in)
        s.B.roof_quad("roof",(T(U0-ov,ve+sgn*ov),EAVE),(T(U1+ov,ve+sgn*ov),EAVE),
                      (T(U1+ov,vk),kn_h),(T(U0-ov,vk),kn_h)) if sgn<0 else \
        s.B.roof_quad("roof",(T(U1+ov,ve+sgn*ov),EAVE),(T(U0-ov,ve+sgn*ov),EAVE),
                      (T(U0-ov,vk),kn_h),(T(U1+ov,vk),kn_h))
        s.B.roof_quad("roof",(T(U0-ov,vk),kn_h),(T(U1+ov,vk),kn_h),
                      (T(U1+ov,VC),TOTAL),(T(U0-ov,VC),TOTAL)) if sgn<0 else \
        s.B.roof_quad("roof",(T(U1+ov,vk),kn_h),(T(U0-ov,vk),kn_h),
                      (T(U0-ov,VC),TOTAL),(T(U1+ov,VC),TOTAL))
    for u in (U0,U1):  # gambrel gable-end infill, fan of triangles
        pts=[(V0,EAVE),(VC-((V1-V0)/2-kn_in),kn_h),(VC,TOTAL),(VC+((V1-V0)/2-kn_in),kn_h),(V1,EAVE)]
        for i in range(len(pts)-1):
            s.B.g.triangle("wall",P(T(u,VC),EAVE),P(T(u,pts[i][0]),pts[i][1]),P(T(u,pts[i+1][0]),pts[i+1][1]))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing -- main gambrel barn + north concrete shed bay eastward
    s.walls(U0,U1,V0,V1,0,EAVE)
    gambrel(s)
    s.walls(U0,13.4,3.9,6.1,0,3.1,sides="NEW")  # shed bay, open south on extension
    s.walls(U0,U1,3.9,6.1,0,3.1,sides="S")      # enclosed south wall beside main barn
    s.roof_shed_v(U0,13.4,3.9,6.1,3.55,3.1,over=0.25)
    for u in (5.0,8.0,11.0,13.2):  # loafing-shed posts, open south
        s.column(u,4.05,0,3.45,0.1,mat="trim")
    # STAGE2
    # Stage 2: openings -- sliding doors, hay door, documented windows
    s.win(Wf,0.5,3.2,0.1,3.4,"door")          # west sliding door, center aisle
    s.win(Wf,0.5,2.4,4.55,7.35,"door")  # stage-5 wider hay door          # west hay door
    s.win(Wf,0.82,0.85,1.2,2.5)               # ladies' toilet 2/2 window
    s.win(Wf,0.18,0.95,0.1,2.3,"door")        # door to north shed bay west end
    s.win(Ef,0.5,3.2,0.1,3.4,"door")          # east sliding door
    s.win(Ef,0.5,0.95,4.5,6.1,"door")         # small hinged haymow door, east
    for t in (0.16,0.38,0.6,0.82):            # four four-light south windows
        s.win(Sf,t,0.85,1.35,2.45)
    s.win(Sf,0.93,0.95,0.1,2.3,"door")        # south-bay door
    for t in (0.27,0.71):                     # haymow side windows, below eave (stage-5: not piercing gambrel)
        s.win(Sf,t,0.85,3.1,4.25)
    # STAGE3
    # Stage 3: materials/refinement -- foundation, hay hood, trim bands
    s.band(U0,U1,V0,V1,0,0.55,mat="accent",off=0.07)  # concrete foundation
    s.roof_gable(U0-1.35,U0+0.1,VC-1.4,VC+1.4,7.5,8.4,axis="u",over=0.15)  # stage-5 true gabled hay hood
    s.box(U0-1.3,U0,VC-0.09,VC+0.09,7.3,7.48,mat="trim")    # hay track beam
    s.band(U0,U1,V0,V1,4.25,4.42,mat="accent",off=0.06)     # white eave trim
    for u in (U0+0.12,U1-0.12):  # white corner boards
        s.box(u-0.09,u+0.09,V0-0.05,V0+0.12,0,EAVE,mat="accent")
        s.box(u-0.09,u+0.09,V1-0.12,V1+0.05,0,EAVE,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 9.2m from 2-1/2-story gambrel form vs 8.4m main-barn width; no Overture height, photos not digitized.",photo_credit="NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
