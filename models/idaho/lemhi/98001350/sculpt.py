#!/usr/bin/env python3
"""Lemhi Boarding School Girls Dormitory (98001350), Hayden Creek Rd., 1/8 mi. SE of jct. with US 93, Lemhi.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Two-story balloon-frame institutional building, irregular T plan, long axis primary elevation, rough ashlar sandstone foundation, narrow clapboard, intersecting hipped asphalt-shingle roof. Main elevation roughly south, five bays: west-end two-bay projection (top of T) with paired 2/2 sash, east recessed foot three bays with single 2/2 sash, four-panel door with transom nearest center, hipped one-story porch inset in crook of T with plain square posts, no railing, modern ramp; two hipped ventilation dormers per slope. East elevation (top of T) four bays, second-story door third bay from front (fire stair removed), brick chimney with flared corbeled cornice between first/second bays. Rear north five bays, two east bays projecting, rear door NE corner, crook doors both stories (rear porch removed), two more brick chimneys at east/west ends, vent dormers. West elevation foot of T, two bays. Plain corner boards/casings, molded soffit. Photos 1-2 viewed from SE and SW: porch in crook, paired west windows, stone foundation, chimneys.
MATCH: Top candidate score 37.3, dist 2.7 m, area 303.2 m2, Overture height 5.45 m. ML outline is T-shaped (19.8 m long axis at 44.5 deg, stepped NW side, 17.4 m max depth) confirming T-plan; model blocks follow outline, SE facade treated as main (roughly south) with west projection, porch inset in crook and recessed east foot per Section 7/photos, inside footprint. Orientation of T top/foot vs compass labels in text is approximate in ML outline; flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.77m at 44.5deg, v depth 17.43m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001350"; NAME="Lemhi Boarding School Girls Dormitory"; GERS="80884531-f9c6-4366-9b05-13cf3b158912"
ANG=44.5; EAVE=6.6; TOTAL=8.7; W=19.77; D=17.43
WALL=[0.48, 0.4, 0.33, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="clapboard"
ANCHOR=(-113.630723983,44.862060317)
FOOTPRINTS=[
 {'gersId': '80884531-f9c6-4366-9b05-13cf3b158912', 'version': 4, 'outline': [[-113.6306634, 44.8621369], [-113.6307395, 44.8620837], [-113.6307811, 44.8621135], [-113.630883, 44.8620422], [-113.6307274, 44.8619305], [-113.6305495, 44.8620551], [-113.6306634, 44.8621369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000307205ca5c685cc061167f805a6e4640e83235095e685cc014f538c2586e4640d5dbb0b75e685cc055f833bc596e46408d26176360685cc0cd621866576e46403bec74d65d685cc0647616bd536e464096404aec5a685cc0cdec4ed2576e4640307205ca5c685cc061167f805a6e4640",-113.630723983,44.862060317)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge): clean T decomposition so the intersecting
    # hipped roofs can be built as one continuous roof (below): cross
    # block u -10.3..-0.7 (west projection + north projection), long bar
    # v -7.6..2.7 (recessed east foot). Union stays inside ML outline;
    # porch crook is u -0.7..2.5 at the recessed v=-7.6 wall.
    s.walls(-10.3,-0.7,-10.06,7.37,0,EAVE)  # cross block (top of T)
    s.walls(-0.7,9.42,-7.6,2.7,0,EAVE)  # long bar / recessed east foot
    # Intersecting hipped roof, hand-built planes over the T union:
    # cross ridge u=-5.5 (Rs..Rn), long ridge v=-2.45 (J..Re), meeting
    # at junction J; valleys run from both re-entrant crook corners
    # (C south porch crook, F north crook) up to J. One eave height,
    # one ridge height -- no stacked slabs.
    E=EAVE; R=8.65
    A=(-10.7,-10.46); B=(-0.3,-10.46); C=(-0.3,-8.0); D=(9.82,-8.0)
    Ee=(9.82,3.1); F=(-0.3,3.1); G=(-0.3,7.77); H=(-10.7,7.77)
    Rs=(-5.5,-5.26); Rn=(-5.5,2.57); J=(-5.5,-2.45); Re=(4.27,-2.45)
    def quad(p,q,r,t): s.B.roof_quad('roof',(T(*p),E),(T(*q),E),(T(*r),R),(T(*t),R))
    def tri(p,q,r): s.B.g.triangle('roof',P(T(*p),E),P(T(*q),E),P(T(*r),R))
    quad(C,D,Re,J)      # south slope, long bar (valley C-J)
    tri(D,Ee,Re)        # east hip
    quad(Ee,F,J,Re)     # north slope, long bar (valley F-J)
    quad(G,F,J,Rn)      # east slope, cross block north of crook
    tri(H,G,Rn)         # north hip, cross block
    quad(A,H,Rn,Rs)     # west slope, cross block
    tri(B,A,Rs)         # south hip, west projection
    quad(C,B,Rs,J)      # east slope, cross block south of porch crook
    s.band(-10.3,-0.7,-10.06,7.37,0,0.8,mat='accent',off=0.05)  # sandstone foundation
    s.band(-0.7,9.42,-7.6,2.7,0,0.8,mat='accent',off=0.05)
    M1=((-10.3,-10.06),(-0.7,-10.06)); M2=((2.5,-7.6),(9.42,-7.6)); Mc=((-0.7,-7.6),(2.5,-7.6))
    E1=((9.42,-7.6),(9.42,2.7)); Wf=((-10.3,7.37),(-10.3,-10.06))
    N1=(( -0.7,7.37),(-10.3,7.37)); N2=((9.42,2.7),(-0.7,2.7))
    Crook=((-0.7,7.37),(-0.7,2.7))  # east face of cross block at rear crook
    for t in (0.28,0.72):  # paired sash, west projection, both floors
        s.win(M1,t,1.7,1.15,2.95); s.win(M1,t,1.7,4.15,5.95)
    for t in (0.2,0.5,0.8):  # single sash, recessed east foot
        s.win(M2,t,0.95,1.15,2.95); s.win(M2,t,0.95,4.15,5.95)
    s.win(Mc,0.5,1.15,0.8,3.15,'door')  # four-panel door with transom, near center
    s.win(Mc,0.5,0.95,4.15,5.95)
    for t in (0.16,0.38,0.84):  # east elevation four bays; 3rd bay upper door below
        s.win(E1,t,0.95,1.15,2.95); s.win(E1,t,0.95,4.15,5.95)
    s.win(E1,0.61,0.95,1.15,2.95); s.win(E1,0.61,1.05,3.6,5.95,'door')
    for t in (0.3,0.62):  # west elevation two bays, SINGLE sash (S7), both floors
        s.win(Wf,t,0.95,1.15,2.95); s.win(Wf,t,0.95,4.15,5.95)
    # Rear (north), five bays total per S7 -- no invented regular rhythm:
    # two bays on cross-block north face (one ground window infilled, so
    # omitted), three on foot north face with NE rear door at east end
    # and the aluminum sash beside it.
    s.win(N1,0.3,0.95,4.15,5.95)  # upper only; ground infilled w/ clapboard
    s.win(N1,0.72,0.95,1.15,2.95); s.win(N1,0.72,0.95,4.15,5.95)
    s.win(N2,0.07,1.05,0.8,3.0,'door')  # NE rear door
    s.win(N2,0.07,0.95,4.15,5.95)
    s.win(N2,0.24,0.95,1.15,2.95); s.win(N2,0.24,0.95,4.15,5.95)  # beside rear door
    s.win(N2,0.55,0.95,1.15,2.95); s.win(N2,0.55,0.95,4.15,5.95)
    # Crook doors both stories (rear porch removed), stacked at re-entrant corner
    s.win(Crook,0.9,1.05,0.8,3.0,'door')
    s.win(Crook,0.9,1.05,3.6,5.95,'door')
    s.box(-0.9,2.7,-10.06,-7.45,3.15,3.38,mat='roof')  # hipped porch roof in crook
    s.roof_hip(-0.9,2.7,-10.06,-7.45,3.38,4.05,0.9,over=0.15)
    for u in (-0.55,0.9,2.35): s.column(u,-9.85,0.8,3.15,0.11)  # plain square posts (round approx.)
    s.box(0.1,1.7,-11.3,-10.06,0.15,0.8,mat='trim')  # modern access ramp block
    # Brick chimneys (wall mat = red-brown brick tone, not light accent)
    # with flared corbeled cornice box below the cap.
    for (cu,cv,top) in ((8.3,-4.8,9.35),(-8.8,5.6,9.15),(7.8,1.2,9.35)):
        s.chimney(cu,cv,7.0,top,w=0.85,mat='wall')
        s.box(cu-0.52,cu+0.52,cv-0.52,cv+0.52,top-0.42,top-0.14,mat='wall')  # corbeled cornice
    for u in (1.5,4.0):  # hipped ventilation dormers, south slope of long bar
        s.box(u-0.6,u+0.6,-6.3,-5.1,6.95,7.7,mat='wall')
        s.pyramid(u,-5.7,0.78,0.78,7.7,8.18)
        s.win(((u-0.6,-6.3),(u+0.6,-6.3)),0.5,0.55,7.1,7.55)
    for u in (1.5,4.0):  # vent dormers, rear (north) slope, similar positions
        s.box(u-0.6,u+0.6,0.35,1.55,6.95,7.7,mat='wall')
        s.pyramid(u,0.95,0.78,0.78,7.7,8.18)
        s.win(((u+0.6,1.55),(u-0.6,1.55)),0.5,0.55,7.1,7.55)
    s.band(-10.3,-0.7,-10.06,7.37,6.3,EAVE,mat='trim',off=0.08)  # molded soffit
    s.band(-0.7,9.42,-7.6,2.7,6.3,EAVE,mat='trim',off=0.08)
    s.steps(Mc,0.5,w=2.0,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 8.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
