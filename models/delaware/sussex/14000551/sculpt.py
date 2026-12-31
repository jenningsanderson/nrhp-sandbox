#!/usr/bin/env python3
"""Burton-Blackstone-Carey Store (103 State St., Millsboro).
Evidence: NPS Text Section 7 + embedded Photos 1-5 and Figure 1 collage viewed (separate Photos PDF not digitized). Built c.1840, two-story frame front-gable commercial building, main facade south onto State Street, original section 20x30 ft, 14-ft-square one-story lean-to rear (north) addition 1918-29, recessed clipped-corner entrance at southeast with two-light double door/transom/sidelights, two rectangular projecting shop display windows (south and east) with lambs-tongue trim, wood shingles at first floor SW/south, vertical metal siding (red in photos) over weatherboard above, asphalt-shingle roof, second-floor six-over-six windows, square attic/gable window, west exterior staircase to second-story landing and board-and-batten door, west first-floor six-over-six window and glass door, east two second-floor six-over-six + fixed nine-light first-floor window, north lean-to two-bay with six-over-six windows and gable-apex window. Sign band on south facade in photos (lettering not modelled).
MATCH: chosen top candidate point-in-footprint BUT footprint 402.3 m2 (26.4x14.8 m uv) is merged/oversize vs documented ~74 m2 store+lean-to; it evidently also covers the 1918 bank east of the store (Section 7) / neighbours. Documented store modelled at the west end of the footprint (bank is east, police north, neither modelled), fronting the south edge; footprint flagged too-big/merged, anchor unverified.
Frame u at -20.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000551"; NAME="Burton-Blackstone-Carey Store"; GERS="3b56513a-cd3e-4e12-91eb-455171e10be7"
ANG=-20.6; EAVE=5.6; TOTAL=8.6
WALL=[0.62, 0.16, 0.1, 1]; ROOF=[0.22, 0.22, 0.23, 1]; ACCENT=[0.14, 0.24, 0.27, 1]; TEXTURE="board"
ANCHOR=(-75.29148281428571, 38.592097585714285)
FOOTPRINTS=[
 {'gersId': '3b56513a-cd3e-4e12-91eb-455171e10be7', 'version': 3, 'outline': [[-75.2915799, 38.5920738], [-75.2912976, 38.5919908], [-75.2912366, 38.5921153], [-75.2915436, 38.5922031], [-75.2915834, 38.5921159], [-75.2915587, 38.5921104], [-75.2915799, 38.5920738]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f1aabd3ea9d252c0c3e80313c94b4340cf59b09ea4d252c035c4c25ac64b43407d19d69ea3d252c00a7b246fca4b4340ebd67ca6a8d252c07f8ba94fcd4b43409dc36b4da9d252c087f82c74ca4b43405057d2e5a8d252c08dcf0946ca4b4340f1aabd3ea9d252c0c3e80313c94b4340",-75.29148281428571,38.592097585714285)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- stage 1: massing ---
    s.box(-7.2,-0.7,-6.3,8.2,0,0.35,mat='trim')
    s.walls(-7,-0.9,-5.4,3.74,0,5.6)  # documented 20x30 ft main block at west end of merged footprint
    s.roof_gable(-7,-0.9,-5.4,3.74,5.6,8.6,axis='v',over=0.35)  # front gable, ridge N-S
    s.walls(-6.2,-1.93,3.74,8.01,0,3.2)  # 14-ft-square rear lean-to
    s.roof_shed_v(-6.2,-1.93,3.74,8.01,4.0,3.1)
    s.walls(-6.6,-2.3,-6.1,-5.4,0,3.1,mat='roof')  # projecting south shop bay, shingle-clad first floor
    s.roof_hip(-6.6,-2.3,-6.2,-5.3,3.1,3.7,0.5,over=0.15,mat='wall')  # red metal bay hood
    s.walls(-0.9,-0.2,-4.6,-2.2,0,3.1,mat='roof')  # projecting east shop display bay (judge: was missing)
    s.roof_hip(-0.9,-0.2,-4.6,-2.2,3.1,3.65,0.45,over=0.15,mat='wall')
    s.seg((-2.3,-6.1),(-0.2,-4.6),0,3.1,mat='roof')  # recessed clipped-corner entrance wall (diagonal)
    s.box(-2.35,-0.15,-6.15,-4.55,3.1,3.38,mat='wall')  # hooded entrance cap over diagonal
    # --- stage 2: openings/features ---
    S=((-6.6,-6.1),(-2.3,-6.1)); E=((-0.9,-5.4),(-0.9,3.74)); Wd=((-7,3.74),(-7,-5.4)); N=((-1.93,8.01),(-6.2,8.01))
    W(S,[0.5],3.0,0.65,2.85)  # south display window
    DG=((-2.3,-6.1),(-0.2,-4.6))
    W(DG,[0.5],1.45,0.1,2.55,'door'); W(DG,[0.13,0.87],0.42,0.65,2.55)  # teal double door + sidelights on clipped corner
    s.box(-0.30,-0.14,-4.25,-2.55,0.65,2.85,mat='accent')  # east display window (box: east face normal flips vs merged-footprint centroid)
    s.box(-0.32,-0.12,-4.32,-2.48,2.85,3.0,mat='trim'); s.box(-0.32,-0.12,-4.32,-2.48,0.5,0.65,mat='trim')
    # no south attic window: front photo shows plain red siding above sign (attic window is at north gable, below)
    W(E,[0.25,0.65],0.9,3.6,5.1); W(E,[0.14],1.0,1.0,2.6)  # east 6/6 upper x2, nine-light lower
    W(Wd,[0.52],1.0,3.2,5.3,'door'); W(Wd,[0.82],0.9,1.0,2.6); W(Wd,[0.66],1.0,0.1,2.5,'door')  # west landing door, lower window/door
    W(N,[0.28,0.72],0.9,1.0,2.6); W(((-0.9,3.74),(-7,3.74)),[0.5],0.9,6.0,7.2)  # lean-to windows, north gable-apex window
    # --- stage 3: materials/refinement ---
    s.box(-6.7,-1.2,-5.64,-5.36,4.55,5.25,mat='trim')  # south sign band (lettering not modelled)
    s.box(-7.05,-0.85,-5.50,-5.40,0.35,3.1,mat='roof')  # wood-shingle full first-storey south front below hood
    s.box(-7.10,-7.0,-5.4,0.6,0.35,3.1,mat='roof')  # shingles wrap southwest/west first floor
    for i in range(7):  # west exterior staircase: open treads, not solid blocks
        s.box(-7.95,-7.15,-4.9+i*0.52,-4.38+i*0.52,0.32+i*0.42,0.48+i*0.42,mat='wall')
    s.box(-8.0,-7.0,-1.7,-0.3,3.0,3.2,mat='wall')  # landing
    for u,v in ((-7.9,-1.6),(-7.9,-0.4),(-7.9,-4.7)): s.column(u,v,0,3.0,r=0.09,mat='wall')
    s.rail(((-7.95,-4.9),(-7.95,-0.4)),3.2,4.1,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/ridge 8.6 m from Photo 1 two-story front-gable proportion; Overture height 4.29 m is for the merged footprint, not used.",photo_credit="NRHP nomination Text PDF Section 7 + Photos 1-5 embedded in Text PDF (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
