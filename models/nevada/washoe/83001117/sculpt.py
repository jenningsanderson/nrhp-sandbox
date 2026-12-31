#!/usr/bin/env python3
"""Graham, William J., House (548 California Ave., Reno).
Evidence: 1928 Tudor Revival, 82 ft long x 30 ft wide + attached garage, brick with half-timbered stucco gables (two north, three west, one south), wood shingle roof, leaded windows, eyebrow window Gordon Ave facade, two brick chimneys, L-shaped front porch with gable covers (Section 7; photo north facade California Ave).
MATCH: ACCEPT top by distance: 7.4 m, score 32.6, 285 m2 vs 82x30 ft + garage.
Frame u at 177 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001117"; NAME="Graham, William J., House"; GERS="54599754-759f-4890-8da1-e12b6186ba90"
ANG=177; EAVE=4.8; TOTAL=7.6
WALL=[0.45, 0.24, 0.18, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.2, 0.14, 0.1, 1]; TEXTURE="brick"
ANCHOR=(-119.818455625, 39.51981500833333)
FOOTPRINTS=[
 {'gersId': '54599754-759f-4890-8da1-e12b6186ba90', 'version': 3, 'outline': [[-119.8183648, 39.5196841], [-119.8183625, 39.5198965], [-119.8184018, 39.5198977], [-119.8184021, 39.5198744], [-119.8184318, 39.5198768], [-119.8185122, 39.5198784], [-119.8185097, 39.5198564], [-119.8185106, 39.519838], [-119.8185105, 39.5198188], [-119.8185123, 39.5197981], [-119.8185147, 39.5196784], [-119.8184345, 39.5196825], [-119.8183648, 39.5196841]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a50cc11660f45dc027e0320285c2434076711b0d60f45dc00667f0f78bc24340347ff1b160f45dc0006201028cc24340939e33b360f45dc089038d3e8bc2434069c0c52f61f45dc07df9ae528bc243402198fe8062f45dc0cbf21a608bc243405d3d827662f45dc0e34e8ea78ac243407a9b487a62f45dc0e99b340d8ac24340b03bdd7962f45dc049ec246c89c24340ebf7698162f45dc0f00280be88c24340e5f27a8b62f45dc0033862d284c24340c2da183b61f45dc0dae6c6f484c24340a50cc11660f45dc027e0320285c24340",-119.818455625,39.51981500833333)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Narrow 9.5x25m + attached garage, half-timbered stucco gable panels/strips, eyebrow window, L porch with gable covers, leaded regular windows.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # documented 82x30ft: narrow 9.5 wide x 25 long + garage (was 12.9x23.3)
    s.box(-5,5,-13,13,0,.45,mat='trim')
    s.walls(-4.75,4.75,-12.5,12.5,.45,4.8); s.roof_gable(-4.75,4.75,-12.5,12.5,4.8,7.6,axis='v',over=.45)  # wood shingle roof
    s.walls(4.75,9.5,6,12.5,.45,3.4); s.roof_gable(4.75,9.5,6,12.5,3.4,5.2,axis='v',over=.35)  # attached garage
    W((4.75,6),(9.5,6),[.5],3.2,.45,2.9,'door')
    for u in (-2.4,2.4):  # two north half-timbered gables
        s.roof_gable(u-2.1,u+2.1,-12.5,-3,4.55,7.3,axis='v',over=.3)
        s.walls(u-2.1,u+2.1,-12.65,-12.5,3.6,5.6,sides='S')  # stucco gable panel
        for du in (-1.4,0,1.4): s.box(u+du-.09,u+du+.09,-12.72,-12.58,3.6,5.6,mat='accent')  # half-timber strips
        W((u-2.1,-12.65),(u+2.1,-12.65),[.5],.85,4.0,5.2)
    W((-4.75,-12.5),(4.75,-12.5),[.2,.5,.8],1.2,1.5,3.6); W((-4.75,-12.5),(4.75,-12.5),[.5],1.2,.45,3.1,'door')
    for seg in [((4.75,-12.5),(4.75,12.5)),((-4.75,12.5),(-4.75,-12.5))]:
        W(seg[0],seg[1],[.18,.38,.58,.78],1.15,1.5,3.6)  # leaded windows, regular
    W((4.75,-12.5),(4.75,12.5),[.28],1.9,4.15,4.75,'arch')  # eyebrow window, Gordon Ave facade
    s.chimney(-2.4,3,4.4,8.3,.85,mat='wall'); s.chimney(2.4,8,4.4,8.3,.85,mat='wall')  # two brick chimneys
    # L-shaped front porch with gable covers
    s.box(-4.75,2,-14.6,-12.5,0,.45,mat='trim'); s.box(-6.6,-4.75,-14.6,-8,0,.45,mat='trim')
    for u in (-4.3,-1.4,1.6): s.column(u,-14.3,.45,3.1,.13)
    for v in (-13.5,-10.5,-8.4): s.column(-6.3,v,.45,3.1,.13)
    s.roof_gable(-4.75,2,-14.6,-12.5,3.25,4.4,axis='u',over=.2); s.roof_gable(-6.6,-4.75,-14.6,-8,3.25,4.2,axis='v',over=.2)
    s.rail(((-4.75,-14.5),(2,-14.5)),.55,1.35,n=10)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m, total 7.6 m from Section 7 story count/dimensions + photo proportion; Overture height 5.229184627532959 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 3, 3, 3],"stage":5}))
if __name__=="__main__":
    main()
